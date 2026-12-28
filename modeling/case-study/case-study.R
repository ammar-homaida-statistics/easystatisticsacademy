# Case study: the sex of Adelie penguins from three body measurements (base R only)
# https://easystatisticsacademy.com/modeling/case-study/

## Step 2: import and check
url <- "https://easystatisticsacademy.com/modeling/case-study/adelie-sex.csv"
d <- read.csv(url, na.strings = "")
colSums(is.na(d))
d <- d[!is.na(d$sex), ]
d$male <- as.integer(d$sex == "male")
d$mass_100g <- d$mass_g / 100
d$id <- paste(d$year, d$nest)
table(d$sex)
length(unique(d$id))

## Step 3: look at the measurements
x <- c("length_mm", "depth_mm", "mass_g")
round(sapply(split(d[x], d$sex), colMeans), 1)
round(sapply(split(d[x], d$sex), function(g) sapply(g, sd)), 1)

## Step 5: fit the model
fit <- glm(male ~ length_mm + depth_mm + mass_100g, family = binomial, data = d)
round(coef(summary(fit)), 3)
round(exp(cbind(OR = coef(fit), confint.default(fit)))[-1, ], 2)

## Step 6: check the model
curved <- update(fit, . ~ . + I(length_mm^2) + I(depth_mm^2) + I(mass_100g^2))
test <- anova(fit, curved, test = "Chisq")
round(c(chisq = test$Deviance[2], p = test[2, "Pr(>Chi)"]), 3)
group <- cut(fitted(fit), c(0, 0.2, 0.8, 1))
data.frame(birds = as.vector(table(group)),
           expected = round(as.vector(tapply(fitted(fit), group, sum)), 1),
           males = as.vector(tapply(d$male, group, sum)))
d[which.max(abs(residuals(fit, "pearson"))), c("year", "nest", "sex", x)]
round(max(ifelse(d$male == 1, 0, fitted(fit))), 3)

## Step 7: how well does it work for new nests?
new <- numeric(nrow(d))
for (k in unique(d$id)) {
  part <- update(fit, data = d[d$id != k, ])
  new[d$id == k] <- predict(part, d[d$id == k, ], type = "response")
}
auc <- function(p, y) mean(outer(p[y == 1], p[y == 0], ">") + 0.5 * outer(p[y == 1], p[y == 0], "=="))
result <- function(p, y) round(c(accuracy = mean((p > 0.5) == y), AUC = auc(p, y), Brier = mean((p - y)^2)), 3)
rbind(same_birds = result(fitted(fit), d$male), new_nests = result(new, d$male))
table(sex = d$sex, called = ifelse(new > 0.5, "male", "female"))
sure <- new < 0.1 | new > 0.9
c(sure = sum(sure), wrong = sum((new[sure] > 0.5) != d$male[sure]))
pair <- merge(data.frame(id = d$id, m = new)[d$male == 1, ], data.frame(id = d$id, f = new)[d$male == 0, ])
c(pairs = nrow(pair), male_higher = sum(pair$m > pair$f))

## Step 8: other reasonable choices
odd <- which.max(abs(residuals(fit, "pearson")))
round(exp(coef(update(fit, data = d[-odd, ])))[-1], 2)
early <- update(fit, data = d[d$year < 2009, ])
late <- d[d$year == 2009, ]
result(predict(early, late, type = "response"), late$male)
round(coef(summary(update(fit, . ~ . + flipper_mm)))["flipper_mm", ], 3)
