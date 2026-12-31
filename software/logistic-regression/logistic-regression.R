# Logistic regression in R (base R only)
# https://easystatisticsacademy.com/software/logistic-regression/

## Step 1: load and look
url <- "https://easystatisticsacademy.com/software/logistic-regression/exam.csv"
d <- read.csv(url, stringsAsFactors = TRUE)
summary(d[, -1])
d <- d[complete.cases(d), ]
nrow(d)
levels(d$passed)
groups <- cut(d$hours, c(0, 5, 10, 15, 30))
round(tapply(d$passed == "yes", groups, mean), 2)
table(groups)

## Step 2: fit the model
fit <- glm(passed ~ hours + course, data = d, family = binomial)
signif(coef(summary(fit)), 3)

## Step 3: odds ratios
round(exp(cbind(OR = coef(fit), confint.default(fit)))[-1, ], 2)
round(exp(5 * coef(fit)[["hours"]]), 2)

## Step 4: check the model
without <- glm(passed ~ hours, data = d, family = binomial)
anova(without, fit, test = "Chisq")
curved <- update(fit, . ~ . + I(hours^2))
round(anova(fit, curved, test = "Chisq")$"Pr(>Chi)"[2], 2)
p <- fitted(fit)
band <- cut(p, c(0, 0.25, 0.5, 0.75, 1))
round(cbind(n = table(band), predicted = tapply(p, band, mean),
            observed = tapply(d$passed == "yes", band, mean)), 2)

## Step 5: predicted probabilities
new <- data.frame(hours = c(5, 10, 10, 15), course = c("no", "no", "yes", "no"))
eta <- predict(fit, new, se.fit = TRUE)
z <- qnorm(0.975)
round(cbind(p = plogis(eta$fit), low = plogis(eta$fit - z * eta$se.fit),
            high = plogis(eta$fit + z * eta$se.fit)), 2)

## Step 6: numbers for the report
or <- exp(coef(fit))
ci <- exp(confint.default(fit))
sprintf("%s: OR %.2f (95%% CI %.2f to %.2f)", names(or)[-1], or[-1], ci[-1, 1], ci[-1, 2])
