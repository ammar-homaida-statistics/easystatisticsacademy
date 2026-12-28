# Simple linear regression in R (base R only)
# https://easystatisticsacademy.com/software/simple-linear-regression/

## Step 1: load and look
url <- "https://easystatisticsacademy.com/software/simple-linear-regression/deliveries.csv"
d <- read.csv(url)
summary(d[, c("distance_km", "minutes")])
d <- d[!is.na(d$minutes), ]
nrow(d)
plot(minutes ~ distance_km, data = d)

## Step 2: fit the line
fit <- lm(minutes ~ distance_km, data = d)
signif(coef(summary(fit)), 4)
round(confint(fit), 2)
round(c(residual_sd = sigma(fit), r_squared = summary(fit)$r.squared), 3)

## Step 3: check the residuals
plot(fitted(fit), resid(fit)); abline(h = 0)
third <- cut(rank(fitted(fit)), 3, labels = c("low", "middle", "high"))
round(tapply(resid(fit), third, mean), 1)
round(tapply(resid(fit), third, sd), 1)
round(range(rstandard(fit)), 2)

## Step 4: predict
new <- data.frame(distance_km = 10)
round(predict(fit, new, interval = "confidence"), 1)
round(predict(fit, new, interval = "prediction"), 1)

## Step 5: numbers for the report
b <- coef(fit)[["distance_km"]]
ci <- confint(fit)["distance_km", ]
sprintf("slope %.2f min per km, 95%% CI %.2f to %.2f, n = %d, R-squared = %.2f",
        b, ci[1], ci[2], nobs(fit), summary(fit)$r.squared)
