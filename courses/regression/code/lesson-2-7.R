# Regression Analysis: From Foundations to Mastery — Lesson 2.7
# https://easystatisticsacademy.com/courses/regression/
# Data: Auto MPG, Quinlan (1993), UCI ML Repository, https://doi.org/10.24432/C5859H (CC BY 4.0).
# Download auto-mpg.data from the UCI page and save it as data/auto-mpg.data next to this script.

# Lesson 2.7 — Hypothesis Tests and Model Comparison
#  Standalone script. Run from the lesson folder (data/auto-mpg.data).

cols <- c("mpg", "cylinders", "displacement", "horsepower", "weight",
          "acceleration", "model_year", "origin", "car_name")
auto <- na.omit(read.table("data/auto-mpg.data", col.names = cols, na.strings = "?"))
auto <- transform(auto, w = weight / 1000, hp = horsepower / 100, disp = displacement / 100)
full <- lm(mpg ~ w + model_year + hp + disp + acceleration, data = auto)
reduced <- lm(mpg ~ w + model_year, data = auto)
round(summary(full)$coefficients, 4)
anova(reduced, full)
c(adj_reduced = summary(reduced)$adj.r.squared, adj_full = summary(full)$adj.r.squared)

# The same F from the estimates of the full model only (Theorem 2.7.1)
L <- cbind(matrix(0, 3, 3), diag(3))
d <- drop(L %*% coef(full))
drop(d %*% solve(L %*% vcov(full) %*% t(L)) %*% d) / 3

# Uses auto from Section 5.1 (run that code first).
cars73 <- subset(auto, model_year == 73)
fit73 <- lm(mpg ~ disp + w, data = cars73)
nrow(cars73); cor(cars73$disp, cars73$w)
summary(fit73)
summary(lm(mpg ~ w, data = cars73))$coefficients

# Uses auto from Section 5.1 (run that code first).
fit2 <- lm(mpg ~ w + model_year, data = auto); m2 <- df.residual(fit2)
glh <- function(theta) {
  d <- coef(fit2)[-1] - theta
  F <- drop(d %*% solve(vcov(fit2)[-1, -1]) %*% d) / 2
  c(F = F, p = pf(F, 2, m2, lower.tail = FALSE))
}
rbind(`(-6.5, 0.75)` = glh(c(-6.5, 0.75)), `(-6, 0.75)` = glh(c(-6, 0.75)))
# The same test as a comparison of models: the restriction becomes an offset
anova(lm(mpg ~ 1 + offset(-6 * w + 0.75 * model_year), data = auto), fit2)

# Self-contained: reads the 392 predictor rows and needs nothing from earlier sections.
cols <- c("mpg", "cylinders", "displacement", "horsepower", "weight",
          "acceleration", "model_year", "origin", "car_name")
auto <- na.omit(read.table("data/auto-mpg.data", col.names = cols, na.strings = "?"))
auto <- transform(auto, w = weight / 1000, hp = horsepower / 100, disp = displacement / 100)
X <- model.matrix(~ w + model_year + hp + disp + acceleration, auto)
X_R <- X[, 1:3]; n <- nrow(X); q <- 3; m <- n - 6; sigma <- 3.43; R <- 10000
sse <- function(X, Y) colSums(qr.resid(qr(X), Y)^2)
W <- solve(crossprod(X))[4:6, 4:6]; crit <- qf(0.95, q, m)
set.seed(2026)
for (extra in list(c(0, 0, 0), c(-2, -1, 0))) {
  mu <- drop(X %*% c(-14.3, -6.63, 0.757, extra))
  Y <- mu + matrix(rnorm(n * R, 0, sigma), n, R)
  sF <- sse(X, Y); F <- (sse(X_R, Y) - sF) / q / (sF / m)
  lambda <- drop(extra %*% solve(W, extra)) / sigma^2
  print(c(lambda = lambda, rejected = mean(F > crit),
          theory = pf(crit, q, m, ncp = lambda, lower.tail = FALSE), F_above_1 = mean(F > 1)))
}
pf(1, q, m, lower.tail = FALSE)
