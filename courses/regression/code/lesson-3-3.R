# Lesson 3.3: Influential Cases. Run from the folder that contains data/auto-mpg.data.

# --- Section 5.1: three measures ---
cols <- c("mpg", "cylinders", "displacement", "horsepower", "weight",
          "acceleration", "model_year", "origin", "car_name")
auto <- na.omit(read.table("data/auto-mpg.data", col.names = cols, na.strings = "?"))
auto <- transform(auto, use = 100 / mpg, w = weight / 1000, hp = horsepower / 100,
                  year = model_year - 76, region = factor(origin))
model <- lm(use ~ w + hp + year + region, data = auto)
n <- nrow(auto); k <- length(coef(model))
D <- cooks.distance(model); dff <- dffits(model)
out <- data.frame(car = auto$car_name, leverage = round(hatvalues(model), 3), t = round(rstudent(model), 2),
                  cook = round(D, 3), dffits = round(dff, 2))
head(out[order(-D), ], 4)
c(median_F = qf(0.5, k, n - k), above_4_n = sum(D > 4 / n), above_dffits = sum(abs(dff) > 2 * sqrt(k / n)))

# --- Section 5.2: which coefficient changes? ---
db <- dfbetas(model); change <- dfbeta(model)
top <- order(-abs(db[, "hp"]))[1:4]
data.frame(car = auto$car_name[top], round(db[top, c("w", "hp")], 2),
           b_hp_without = round(coef(model)["hp"] - change[top, "hp"], 3))
summary(model)$coefficients["hp", 1:2]
max(abs(coef(model) - coef(update(model, data = auto[-top[1], ])) - change[top[1], ]))

# --- Section 5.3: a group of cars ---
trucks <- auto$car_name %in% c("hi 1200d", "chevy c20", "ford f250", "dodge d200")
without <- update(model, data = auto[!trucks, ])
d <- coef(model) - coef(without)
c(one_at_a_time = round(D[trucks], 3), sum = sum(D[trucks]),
  together = c(t(d) %*% crossprod(model.matrix(model)) %*% d) / (k * sigma(model)^2))
round(cbind(all = coef(model), without_trucks = coef(without),
            change_in_SE = -d / sqrt(diag(vcov(model)))), 3)
