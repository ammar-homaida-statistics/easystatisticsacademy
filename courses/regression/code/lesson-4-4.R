# Lesson 4.4: Validation on New Data. Run from the folder that contains data/auto-mpg.data.

# --- Section 5.1: two rules fitted to the cars of 1970 to 1978 ---
cols <- c("mpg", "cylinders", "displacement", "horsepower", "weight",
          "acceleration", "model_year", "origin", "car_name")
auto <- na.omit(read.table("data/auto-mpg.data", col.names = cols, na.strings = "?"))
auto <- transform(auto, gp100m = 100 / mpg, w = weight / 1000, hp = horsepower / 100, year = model_year - 76)
old <- subset(auto, model_year <= 78); new <- subset(auto, model_year >= 79)

rules <- list("without year" = lm(gp100m ~ w + hp, data = old),
              "with year" = lm(gp100m ~ w + hp + year, data = old))
for (name in names(rules)) {
  fit <- rules[[name]]
  loo <- sqrt(mean((resid(fit) / (1 - hatvalues(fit)))^2))
  cat(sprintf("%s: coefficients %s, leave-one-out RMSE %.3f\n", name, paste(round(coef(fit), 3), collapse = " "), loo))
}

# --- Section 5.2: the cars of 1979 to 1982 ---
validate <- function(y, p) {
  r <- y - p; line <- unname(coef(lm(y ~ p)))
  c(cars = length(y), RMSE = sqrt(mean(r^2)), "mean error" = mean(r),
    "SD of errors" = sqrt(mean((r - mean(r))^2)), intercept = line[1], slope = line[2])
}
pred <- lapply(rules, predict, newdata = new)
print(round(sapply(pred, validate, y = new$gp100m), 3))

# --- Section 5.3: how certain is this? ---
maker <- sub(" .*", "", new$car_name)
same <- c(vw = "volkswagen", vokswagen = "volkswagen", maxda = "mazda", chevy = "chevrolet", "mercedes-benz" = "mercedes")
maker <- ifelse(maker %in% names(same), same[maker], maker)
for (name in names(pred)) {
  r <- new$gp100m - pred[[name]]
  m <- length(r); g <- length(unique(maker))
  group <- sqrt(g / (g - 1) * sum(tapply(r - mean(r), maker, sum)^2)) / m
  rmse <- sqrt(mean(r^2)); se <- sd(r^2) / sqrt(m) / (2 * rmse)
  cat(sprintf("%s: mean error %.3f, SE %.3f, SE by %d makers %.3f; RMSE %.3f, SE %.3f\n",
              name, mean(r), sd(r) / sqrt(m), g, group, rmse, se))
}
print(round(cbind(sapply(pred, function(p) tapply(new$gp100m - p, new$model_year, mean)), cars = table(new$model_year)), 2))

# --- Section 5.4: update with 1979, test on 1980 to 1982 ---
first <- new$model_year == 79
for (name in names(pred)) {
  r <- new$gp100m - pred[[name]]
  shift <- mean(r[first]); before <- r[!first]; after <- before - shift
  cat(sprintf("%s: shift %.3f; 1980 to 1982: RMSE %.3f before, %.3f after, mean error %.3f and %.3f\n",
              name, shift, sqrt(mean(before^2)), sqrt(mean(after^2)), mean(before), mean(after)))
}

old_par <- par(mfrow = c(1, 2), mar = c(4, 4, 3, 1))
for (name in names(pred)) {
  plot(pred[[name]], new$gp100m, pch = 16, col = "#0f766eb3", xlim = c(2, 7.3), ylim = c(2, 7.3),
       xlab = "predicted gallons per 100 miles", ylab = "observed gallons per 100 miles", main = paste("Rule", name))
  abline(0, 1, col = "#334155", lwd = 1.6)
  abline(lm(new$gp100m ~ pred[[name]]), col = "#b45309", lty = 2, lwd = 2)
}
par(old_par)
