# Multiple linear regression in R (base R only)
# https://easystatisticsacademy.com/software/multiple-linear-regression/

## Step 1: load and look
url <- "https://easystatisticsacademy.com/software/multiple-linear-regression/tours.csv"
d <- read.csv(url, stringsAsFactors = TRUE)
summary(d[, -1])
d <- d[complete.cases(d), ]
nrow(d)
round(cor(d$distance_km, d$parcels), 2)
pairs(d[, c("minutes", "distance_km", "parcels")])

## Step 2: fit the model
fit <- lm(minutes ~ distance_km + parcels + traffic, data = d)
signif(coef(summary(fit)), 3)
round(confint(fit), 2)
round(c(residual_sd = sigma(fit), adj_r2 = summary(fit)$adj.r.squared), 3)

## Step 3: compare with the simple regression
simple <- lm(minutes ~ distance_km, data = d)
round(c(simple = coef(simple)[["distance_km"]],
        multiple = coef(fit)[["distance_km"]]), 2)
anova(simple, fit)

## Step 4: check the model
plot(fitted(fit), resid(fit)); abline(h = 0)
round(tapply(resid(fit), d$traffic, sd), 1)
round(range(rstandard(fit)), 2)
others <- lm(distance_km ~ parcels + traffic, data = d)
round(1 / (1 - summary(others)$r.squared), 2)

## Step 5: predict
new <- data.frame(distance_km = 10, parcels = 6, traffic = "rush")
round(predict(fit, new, interval = "confidence"), 1)
round(predict(fit, new, interval = "prediction"), 1)

## Step 6: numbers for the report
b <- coef(fit)
ci <- confint(fit)
sprintf("%s: %.2f (95%% CI %.2f to %.2f)", names(b)[-1], b[-1], ci[-1, 1], ci[-1, 2])
