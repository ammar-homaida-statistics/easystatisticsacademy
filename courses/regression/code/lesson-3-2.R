# Lesson 3.2: Residuals, Leverage and the Hat Matrix. Run from the folder that contains data/auto-mpg.data.

# --- Section 5.1: leverage ---
cols <- c("mpg", "cylinders", "displacement", "horsepower", "weight",
          "acceleration", "model_year", "origin", "car_name")
auto <- na.omit(read.table("data/auto-mpg.data", col.names = cols, na.strings = "?"))
auto <- transform(auto, use = 100 / mpg, w = weight / 1000, hp = horsepower / 100,
                  year = model_year - 76, region = factor(origin))
model <- lm(use ~ w + hp + year + region, data = auto)
h <- hatvalues(model); n <- nrow(auto); k <- length(coef(model))
c(sum = sum(h), average = mean(h), limit = 2 * k / n, above = sum(h > 2 * k / n))
head(cbind(auto[c("car_name", "model_year", "weight", "horsepower")], leverage = round(h, 3))[order(-h), ], 4)
P <- model.matrix(model)[, -1]
max(abs(h - 1 / n - mahalanobis(P, colMeans(P), cov(P)) / (n - 1)))

# --- Section 5.2: residuals and outliers ---
e <- residuals(model); r <- rstandard(model); t_i <- rstudent(model); df <- df.residual(model)
out <- data.frame(car = auto$car_name, mpg = auto$mpg, fitted_mpg = 100 / fitted(model), e, h, r, t = t_i)
head(transform(out[order(-abs(t_i)), ], fitted_mpg = round(fitted_mpg, 1), e = round(e, 2), h = round(h, 3),
               r = round(r, 2), t = round(t, 2)), 4)
p_one <- 2 * pt(-max(abs(t_i)), df - 1)
c(p = p_one, bonferroni_p = min(1, n * p_one), limit = qt(1 - 0.025 / n, df - 1))
c(above_2 = sum(abs(t_i) > 2), expected = n * 2 * pt(-2, df - 1))
c(with_fitted = cor(e, fitted(model)), with_y = cor(e, auto$use))

# --- Section 5.3: leaving one car out ---
for (j in c(which.max(abs(t_i)), which.max(h))) {
  small <- update(model, data = auto[-j, ])
  error <- auto$use[j] - predict(small, auto[j, ])
  print(c(e = unname(e[j]), shortcut = unname(e[j] / (1 - h[j])), refitted = unname(error),
          weight_all = unname(coef(model)[2]), weight_without = unname(coef(small)[2])))
}
press <- sum((e / (1 - h))^2)
c(SSE = sum(e^2), PRESS = press, error_data = sqrt(mean(e^2)), error_left_out = sqrt(press / n))
