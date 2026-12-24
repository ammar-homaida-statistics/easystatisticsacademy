# Regression Analysis: From Foundations to Mastery — Lesson 2.12
# https://easystatisticsacademy.com/courses/regression/
# Data: Auto MPG, Quinlan (1993), UCI ML Repository, https://doi.org/10.24432/C5859H (CC BY 4.0).
# Download auto-mpg.data from the UCI page and save it as data/auto-mpg.data next to this script.

# Lesson 2.12 — Case Study: Weight and Fuel Use

cols <- c("mpg", "cylinders", "displacement", "horsepower", "weight",
          "acceleration", "model_year", "origin", "car_name")
raw <- read.table("data/auto-mpg.data", col.names = cols, na.strings = "?")
auto <- transform(na.omit(raw), w = weight / 1000, hp = horsepower / 100, year = model_year - 76,
                  region = factor(origin, levels = 1:3, labels = c("USA", "Europe", "Japan")),
                  use = 100 / mpg)           # gallons per 100 miles
c(cars = nrow(raw), complete = nrow(auto), missing_horsepower = sum(is.na(raw$horsepower)))
aggregate(cbind(use, w, hp) ~ region, data = auto, FUN = mean)
round(cor(auto[c("use", "w", "hp", "year")]), 2)

# Uses auto from Section 5.1 (run that code first).
reset <- function(model) {
  d <- transform(auto, f = as.vector(scale(fitted(model))))
  anova(model, lm(update(formula(model), . ~ . + I(f^2) + I(f^3)), data = d))[2, c("F", "Pr(>F)")]
}
m_mpg <- lm(mpg ~ w + hp + year + region, data = auto)
m_log <- update(m_mpg, log(mpg) ~ .)
m_curved <- update(m_mpg, . ~ . + I(w^2) + I(hp^2))
m_use <- update(m_mpg, use ~ .)
rbind(mpg = reset(m_mpg), log = reset(m_log), curved = reset(m_curved), use = reset(m_use))
cv_rmse <- function(model, back, folds) {    # error in mpg for cars that were left out
  err <- numeric(nrow(auto))
  for (k in 1:10) {
    out <- folds == k
    err[out] <- auto$mpg[out] - back(predict(update(model, data = auto[!out, ]), auto[out, ]))
  }
  sqrt(mean(err^2))
}
set.seed(2026)
splits <- replicate(50, sample(rep_len(1:10, nrow(auto))), simplify = FALSE)
cv <- function(model, back) mean(sapply(splits, function(f) cv_rmse(model, back, f)))
c(mpg = cv(m_mpg, identity), curved = cv(m_curved, identity), log = cv(m_log, exp),
  use = cv(m_use, function(v) 100 / v))

# Uses auto and m_use from Sections 5.1 and 5.2 (run that code first).
X <- model.matrix(m_use); e <- resid(m_use); h <- hatvalues(m_use)
bp <- nrow(X) * summary(lm(e^2 ~ X[, -1]))$r.squared
c(BP = bp, p = pchisq(bp, ncol(X) - 1, lower.tail = FALSE))
C <- solve(crossprod(X)); hc3 <- C %*% crossprod(X * (e / (1 - h))) %*% C
q <- qt(0.975, df.residual(m_use)); se <- sqrt(diag(hc3)); b <- coef(m_use)
round(cbind(estimate = b, SE = sqrt(diag(vcov(m_use))), HC3 = se, lower = b - q * se, upper = b + q * se), 3)
round(diag(solve(cor(X[, -1]))), 1)          # variance inflation factors
i <- which.max(cooks.distance(m_use))
list(car = auto$car_name[i], D = max(cooks.distance(m_use)), slope_without = coef(update(m_use, data = auto[-i, ]))["w"])

# Uses auto, m_use and hc3 from Sections 5.1 to 5.3 (run that code first).
sapply(list(weight = use ~ w, with_hp = use ~ w + hp, all = formula(m_use)),
       function(f) summary(lm(f, data = auto))$coefficients["w", 1:2])
car <- data.frame(w = 3, hp = 1, year = 0, region = "USA")
new <- predict(m_use, car, interval = "prediction")
x0 <- c(1, 3, 1, 0, 0, 0); q <- qt(0.975, df.residual(m_use))
rbind(mean = new[1] + c(-1, 1) * q * sqrt(drop(x0 %*% hc3 %*% x0)), one_car = new[2:3])
rev(100 / new)                               # in mpg: lower, upper, fitted
third <- cut(rank(fitted(m_use)), 3, labels = c("low", "middle", "high"))
tapply(resid(m_use), third, sd)
