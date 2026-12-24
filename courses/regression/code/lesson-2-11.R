# Regression Analysis: From Foundations to Mastery — Lesson 2.11
# https://easystatisticsacademy.com/courses/regression/
# Data: Auto MPG, Quinlan (1993), UCI ML Repository, https://doi.org/10.24432/C5859H (CC BY 4.0).
# Download auto-mpg.data from the UCI page and save it as data/auto-mpg.data next to this script.

# Lesson 2.11 — Polynomial Terms and Model Specification

cols <- c("mpg", "cylinders", "displacement", "horsepower", "weight",
          "acceleration", "model_year", "origin", "car_name")
auto <- na.omit(read.table("data/auto-mpg.data", col.names = cols, na.strings = "?"))
auto$x <- auto$horsepower / 100
fits <- lapply(1:5, function(k) lm(mpg ~ poly(x, k), data = auto))
t(sapply(fits, function(f) c(SSE = deviance(f), AIC = AIC(f), tail(summary(f)$coefficients, 1)[3:4])))
logx <- lm(mpg ~ log(x), data = auto)
c(SSE = deviance(logx), AIC = AIC(logx))

# Uses auto from Section 5.1 (run that code first).
quad <- lm(mpg ~ x + I(x^2), data = auto)
b <- coef(quad); V <- vcov(quad); h <- c(0.7, 1, 1.5, 2)
slope <- b[2] + 2 * b[3] * h
se <- sqrt(V[2, 2] + 4 * h * V[2, 3] + 4 * h^2 * V[3, 3])
q <- qt(0.975, df.residual(quad))
round(data.frame(hp = 100 * h, slope, se, lower = slope - q * se, upper = slope + q * se), 2)
turn <- unname(-b[2] / (2 * b[3]))
c(turning_point = 100 * turn, cars_above = sum(auto$x > turn))
coef(lm(mpg ~ I(x - mean(x)) + I((x - mean(x))^2), data = auto))

# Uses auto from Section 5.1 (run that code first).
reset <- function(model) {                   # powers of the standardized fitted values
  d <- transform(auto, f = as.vector(scale(fitted(model))))
  anova(model, lm(update(formula(model), . ~ . + I(f^2) + I(f^3)), data = d))[2, c("F", "Pr(>F)")]
}
rbind(line = reset(lm(mpg ~ x, data = auto)), quadratic = reset(lm(mpg ~ x + I(x^2), data = auto)),
      log_x = reset(lm(mpg ~ log(x), data = auto)), gallons = reset(lm(I(100 / mpg) ~ x, data = auto)))

# Self-contained: y = x + g z + error; the slope of x with and without z.
n <- 50; R <- 10000; r <- 0.7
set.seed(2026)
std <- function(v) (v - mean(v)) / sqrt(mean((v - mean(v))^2))
x <- std(rnorm(n)); v <- std(resid(lm(rnorm(n) ~ x)))
z <- r * x + sqrt(1 - r^2) * v               # correlation exactly 0.7
E <- matrix(rnorm(n * R), n, R)
check <- function(X, g) {
  C <- solve(crossprod(X)); Y <- x + g * z + E; b <- C %*% crossprod(X, Y); m <- n - ncol(X)
  se <- sqrt(colSums((Y - X %*% b)^2) / m * C[2, 2])
  c(mean = mean(b[2, ]), SD = sd(b[2, ]), RMSE = sqrt(mean((b[2, ] - 1)^2)),
    coverage = mean(abs(b[2, ] - 1) < qt(0.975, m) * se))
}
for (g in c(0.1, 0.5)) print(round(rbind(x_only = check(cbind(1, x), g), x_and_z = check(cbind(1, x, z), g)), 3))
