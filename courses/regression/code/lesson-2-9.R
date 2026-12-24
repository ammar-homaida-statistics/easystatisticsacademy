# Regression Analysis: From Foundations to Mastery — Lesson 2.9
# https://easystatisticsacademy.com/courses/regression/
# Data: Auto MPG, Quinlan (1993), UCI ML Repository, https://doi.org/10.24432/C5859H (CC BY 4.0).
# Download auto-mpg.data from the UCI page and save it as data/auto-mpg.data next to this script.

# Lesson 2.9 — Categorical Predictors
#  Standalone script. Run from the lesson folder (data/auto-mpg.data).

cols <- c("mpg", "cylinders", "displacement", "horsepower", "weight",
          "acceleration", "model_year", "origin", "car_name")
auto <- na.omit(read.table("data/auto-mpg.data", col.names = cols, na.strings = "?"))
auto <- transform(auto, w = weight / 1000, hp = horsepower / 100,
                  region = factor(origin, levels = 1:3, labels = c("USA", "Europe", "Japan")))
aggregate(cbind(mpg, w) ~ region, data = auto, FUN = mean); table(auto$region)
summary(lm(mpg ~ region, data = auto))        # differences between group means
summary(lm(mpg ~ w + region, data = auto))    # differences at the same weight

# Uses auto from Section 5.1 (run that code first).
usa   <- lm(mpg ~ w + region, data = auto)
japan <- lm(mpg ~ w + relevel(region, ref = "Japan"), data = auto)
summary(japan)$coefficients
max(abs(fitted(usa) - fitted(japan)))         # the fit has not changed
c(deviance(usa), deviance(japan))

# Uses auto and usa from Sections 5.1 and 5.2 (run that code first).
anova(lm(mpg ~ w, data = auto), usa)                       # does region add anything to weight?
anova(lm(mpg ~ w + origin, data = auto), usa)              # codes 1, 2, 3 as a number
other <- c(1, 3, 2)[auto$origin]                           # the same groups, other codes
c(deviance(lm(mpg ~ w + origin, data = auto)), deviance(lm(mpg ~ w + other, data = auto)))

# Self-contained: six groups with equal means; how often is something declared significant?
k <- 6; size <- 10; R <- 10000; g <- factor(rep(1:k, each = size))
set.seed(2026)
one <- function() {
  s <- summary(lm(rnorm(k * size) ~ g)); f <- s$fstatistic
  c(any_t = min(s$coefficients[-1, 4]) < 0.05, F = pf(f[1], f[2], f[3], lower.tail = FALSE) < 0.05)
}
rowMeans(replicate(R, one()))
