# Lesson 3.4: Unequal Variances. Run from the folder that contains data/auto-mpg.data.

# --- Section 5.1: find the pattern ---
cols <- c("mpg", "cylinders", "displacement", "horsepower", "weight",
          "acceleration", "model_year", "origin", "car_name")
auto <- na.omit(read.table("data/auto-mpg.data", col.names = cols, na.strings = "?"))
auto <- transform(auto, use = 100 / mpg, w = weight / 1000, hp = horsepower / 100,
                  year = model_year - 76, region = factor(origin))
model <- lm(use ~ w + hp + year + region, data = auto)
n <- nrow(auto); k <- length(coef(model)); e <- residuals(model); f <- fitted(model); X <- model.matrix(model)
koenker <- function(Z, u) {
  stat <- n * summary(lm(u ~ Z))$r.squared
  c(statistic = stat, p = pchisq(stat, NCOL(Z), lower.tail = FALSE))
}
rbind(all_predictors = koenker(X[, -1], e^2), fitted_values = koenker(f, e^2))
quarter <- cut(f, quantile(f), include.lowest = TRUE, labels = 1:4)
rms <- sqrt(tapply(e^2, quarter, mean)); mean_f <- tapply(f, quarter, mean)
round(cbind(fitted = mean_f, rms, ratio = rms / mean_f), 3)
coef(lm(log(e^2) ~ log(f)))[2]

# --- Section 5.2: robust standard errors ---
h <- hatvalues(model); C <- solve(crossprod(X))
sandwich_se <- function(v) sqrt(diag(C %*% crossprod(X * sqrt(v)) %*% C))
usual <- sqrt(diag(vcov(model))); hc0 <- sandwich_se(e^2); hc3 <- sandwich_se((e / (1 - h))^2)
round(cbind(estimate = coef(model), usual, HC0 = hc0, HC3 = hc3, ratio = hc3 / usual), 3)
all.equal(hc3^2, colSums(dfbeta(model)^2))                # deletion changes from Lesson 3.3
# With the sandwich package: sqrt(diag(sandwich::vcovHC(model, type = "HC3")))

# --- Section 5.3: weighted least squares ---
auto$weights_f <- 1 / f^2                                 # standard deviation proportional to the mean
weighted <- update(model, weights = weights_f)
ew <- residuals(weighted); hw <- hatvalues(weighted); Cw <- summary(weighted)$cov.unscaled
robust_w <- sqrt(diag(Cw %*% crossprod(X * (auto$weights_f * ew / (1 - hw))) %*% Cw))
round(cbind(OLS = coef(model), HC3 = hc3, WLS = coef(weighted),
            WLS_usual = sqrt(diag(vcov(weighted))), WLS_HC3 = robust_w), 3)
koenker(f, auto$weights_f * ew^2)
half <- function(fit, extra) qt(0.975, n - k) * sqrt(fit$se.fit^2 + extra)
half_ols <- half(predict(model, se.fit = TRUE), sigma(model)^2)
half_wls <- half(predict(weighted, se.fit = TRUE), sigma(weighted)^2 * f^2)
round(cbind(half_OLS = tapply(half_ols, quarter, mean), inside_OLS = tapply(abs(e) <= half_ols, quarter, mean),
            half_WLS = tapply(half_wls, quarter, mean), inside_WLS = tapply(abs(ew) <= half_wls, quarter, mean)), 3)
