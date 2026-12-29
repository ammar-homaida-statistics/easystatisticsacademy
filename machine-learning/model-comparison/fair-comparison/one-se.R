# Speed (mph) and stopping distance (ft) of 50 cars: built into R
speed <- cars$speed
dist <- cars$dist
fold <- rep(1:10, 5)               # the same ten folds for every model
x <- (speed - 15) / 10

mse <- matrix(NA, 10, 6)           # one row per fold, one column per degree
for (degree in 1:6) {
  X <- outer(x, 0:degree, "^")
  for (f in 1:10) {
    test <- fold == f
    b <- lm.fit(X[!test, ], dist[!test])$coefficients
    mse[f, degree] <- mean((dist[test] - X[test, ] %*% b)^2)
  }
}

error <- colMeans(mse)
se <- apply(mse, 2, sd) / sqrt(10)
best <- which.min(error)
limit <- error[best] + se[best]
gap <- mse - mse[, best]           # differences from the best model, fold by fold
se_gap <- apply(gap, 2, sd) / sqrt(10)
for (d in 1:6) {
  cat(d, sprintf("%.1f %.1f %.1f %.1f", error[d], se[d], mean(gap[, d]), se_gap[d]), "\n")
}
cat("best:", best, sprintf("limit: %.1f", limit), "chosen:", which(error <= limit)[1], "\n")
