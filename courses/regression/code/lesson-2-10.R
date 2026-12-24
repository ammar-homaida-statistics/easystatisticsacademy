# Regression Analysis: From Foundations to Mastery — Lesson 2.10
# https://easystatisticsacademy.com/courses/regression/
# Data: Auto MPG, Quinlan (1993), UCI ML Repository, https://doi.org/10.24432/C5859H (CC BY 4.0).
# Download auto-mpg.data from the UCI page and save it as data/auto-mpg.data next to this script.

# Lesson 2.10 — Interaction Terms
#  Standalone script. Run from the lesson folder (data/auto-mpg.data).

cols <- c("mpg", "cylinders", "displacement", "horsepower", "weight",
          "acceleration", "model_year", "origin", "car_name")
auto <- na.omit(read.table("data/auto-mpg.data", col.names = cols, na.strings = "?"))
auto <- transform(auto, w = weight / 1000, hp = horsepower / 100,
                  region = factor(origin, levels = 1:3, labels = c("USA", "Europe", "Japan")))
parallel <- lm(mpg ~ w + region, data = auto)
full <- lm(mpg ~ w * region, data = auto)     # w + region + w:region
summary(full)$coefficients
anova(parallel, full)                         # are the slopes equal?
anova(lm(mpg ~ w, data = auto), full)         # is one line enough?
sapply(split(auto, auto$region), function(d) coef(lm(mpg ~ w, data = d)))

# Uses auto from Section 5.1 (run that code first).
fit <- lm(mpg ~ w * hp, data = auto)
b <- coef(fit); V <- vcov(fit); h <- c(0.7, 1, 1.5, 2)
slope <- b["w"] + b["w:hp"] * h
se <- sqrt(V["w", "w"] + 2 * h * V["w", "w:hp"] + h^2 * V["w:hp", "w:hp"])
q <- qt(0.975, df.residual(fit))
round(data.frame(hp = 100 * h, slope, se, lower = slope - q * se, upper = slope + q * se), 2)

# Uses auto and fit from Sections 5.1 and 5.2 (run that code first).
centred <- lm(mpg ~ I(w - mean(w)) * I(hp - mean(hp)), data = auto)
summary(centred)$coefficients
max(abs(fitted(fit) - fitted(centred)))
sse <- function(shift) deviance(lm(mpg ~ I(w - shift) + I((w - shift) * hp), data = auto))   # hp left out
c(shift_0 = sse(0), shift_mean = sse(mean(auto$w)))

# Self-contained: two parallel lines; how often does the test find an interaction?
n <- 60; R <- 10000; d <- rep(0:1, each = n / 2); x <- rep(seq(2, 5, length.out = n / 2), 2)
set.seed(2026)
Y <- 2 * x + 1.0 * d + matrix(rnorm(n * R), n, R)
reject <- function(X) {                       # last column of X: the product x * d
  C <- solve(crossprod(X)); b <- C %*% crossprod(X, Y); m <- n - ncol(X); j <- ncol(X)
  s2 <- colSums((Y - X %*% b)^2) / m
  mean(abs(b[j, ] / sqrt(s2 * C[j, j])) > qt(0.975, m))
}
c(with_main_effect = reject(cbind(1, x, d, x * d)), without = reject(cbind(1, x, x * d)))
