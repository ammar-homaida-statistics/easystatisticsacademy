# Regression Analysis: From Foundations to Mastery — Lesson 2.8
# https://easystatisticsacademy.com/courses/regression/
# Data: Auto MPG, Quinlan (1993), UCI ML Repository, https://doi.org/10.24432/C5859H (CC BY 4.0).
# Download auto-mpg.data from the UCI page and save it as data/auto-mpg.data next to this script.

# Lesson 2.8 — The ANOVA Table and Sums of Squares
#  Standalone script. Run from the lesson folder (data/auto-mpg.data).

cols <- c("mpg", "cylinders", "displacement", "horsepower", "weight",
          "acceleration", "model_year", "origin", "car_name")
auto <- na.omit(read.table("data/auto-mpg.data", col.names = cols, na.strings = "?"))
auto <- transform(auto, w = weight / 1000, hp = horsepower / 100, disp = displacement / 100)
fit <- lm(mpg ~ w + model_year + hp, data = auto)
SST <- sum((auto$mpg - mean(auto$mpg))^2); SSE <- deviance(fit); m <- df.residual(fit)
MSR <- (SST - SSE) / 3; MSE <- SSE / m
c(SSR = SST - SSE, SSE = SSE, SST = SST, MSR = MSR, MSE = MSE, F = MSR / MSE)
summary(fit)$fstatistic

# Uses auto and fit from Section 5.1 (run that code first).
anova(fit)                                        # sequential: weight, year, horsepower
anova(lm(mpg ~ hp + model_year + w, data = auto)) # sequential: horsepower, year, weight
drop1(fit, test = "F")                            # partial: each term given the others

# Self-contained: twelve observations in an unbalanced 2 x 2 layout.
d <- data.frame(A = factor(rep(c("a1", "a1", "a2", "a2"), c(4, 1, 2, 5))),
                B = factor(rep(c("b1", "b2", "b1", "b2"), c(4, 1, 2, 5))),
                y = c(10, 12, 14, 12,  20,  13, 15,  17, 19, 18, 18, 18))
with(d, tapply(y, list(A, B), mean)); with(d, table(A, B))
anova(lm(y ~ A * B, data = d))                                  # Type I, A first
anova(lm(y ~ B * A, data = d))                                  # Type I, B first
library(car)
Anova(lm(y ~ A * B, data = d), type = 2)                        # Type II
sum0 <- list(A = "contr.sum", B = "contr.sum")
Anova(lm(y ~ A * B, data = d, contrasts = sum0), type = 3)      # Type III, sum-to-zero coding
Anova(lm(y ~ A * B, data = d), type = 3)                        # treatment coding: other hypotheses

# Self-contained: only B has an effect; how often is A declared significant?
size <- c(16, 4, 8, 20); A <- rep(c(0, 0, 1, 1), size); B <- rep(c(0, 1, 0, 1), size)
n <- length(A); R <- 10000; crit <- qf(0.95, 1, n - 3)
sse <- function(X, Y) colSums(qr.resid(qr(X), Y)^2)
set.seed(2026)
Y <- 1.0 * B + matrix(rnorm(n * R), n, R)
full <- sse(cbind(1, A, B), Y); mse <- full / (n - 3)
first <- (sse(matrix(1, n), Y) - sse(cbind(1, A), Y)) / mse      # SS(A)
last  <- (sse(cbind(1, B), Y) - full) / mse                      # SS(A | B)
c(A_first = mean(first > crit), A_after_B = mean(last > crit))
