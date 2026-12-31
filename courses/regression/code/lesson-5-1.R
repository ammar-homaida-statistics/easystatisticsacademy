# Lesson 5.1: Ridge Regression. Run from the folder that contains data/auto-mpg.data.

# --- Section 5.1: least squares with 25 cars ---
cols <- c("mpg", "cylinders", "displacement", "horsepower", "weight",
          "acceleration", "model_year", "origin", "car_name")
auto <- na.omit(read.table("data/auto-mpg.data", col.names = cols, na.strings = "?"))
X_all <- with(auto, cbind(weight = weight / 1000, horsepower = horsepower / 100, displacement = displacement / 100,
                          cylinders, acceleration, year = model_year - 76))
y_all <- 100 / auto$mpg                                   # gallons per 100 miles

prepare <- function(rows) {                               # centre, and scale every column to length 1
  X <- X_all[rows, ]; centre <- colMeans(X)
  length <- sqrt(colSums(sweep(X, 2, centre)^2))
  list(centre = centre, length = length, Z = scale(X, centre, length), y = y_all[rows])
}
rows <- seq(1, length(y_all), by = 16)                    # every 16th car of the file
d <- prepare(rows); Z <- d$Z; y <- d$y
n <- nrow(Z); p <- ncol(Z)
R <- crossprod(Z)                                         # correlation matrix
gamma <- drop(solve(R, crossprod(Z, y - mean(y))))
s2 <- sum((y - mean(y) - Z %*% gamma)^2) / (n - p - 1)
vif <- diag(solve(R))
print(round(cbind(estimate = gamma / d$length, SE = sqrt(s2 * vif) / d$length, scaled = gamma, VIF = vif), 3))
cat("n =", n, " residual SD =", round(sqrt(s2), 3), " eigenvalues:", round(eigen(R)$values, 3), "\n")

# --- Section 5.2: the ridge trace ---
ridge <- function(Z, y, k) {                              # scaled coefficients, effective number, leave-one-out RMSE
  A <- solve(crossprod(Z) + k * diag(ncol(Z)), t(Z))
  g <- drop(A %*% (y - mean(y)))
  h <- 1 / length(y) + rowSums(Z * t(A))
  e <- y - mean(y) - drop(Z %*% g)
  list(g = g, size = 1 + sum(diag(A %*% Z)), loo = sqrt(mean((e / (1 - h))^2)))
}
trace <- sapply(c(0, 0.01, 0.03, 0.1, 0.3, 1, 3), function(k) {
  r <- ridge(Z, y, k); c(setNames(r$g, colnames(Z)), "effective number" = r$size, "leave-one-out" = r$loo)
})
colnames(trace) <- c(0, 0.01, 0.03, 0.1, 0.3, 1, 3)
print(round(trace, 3))

# --- Section 5.3: choose k, and test the rule on the other cars ---
grid <- c(0, 10^seq(-4, 1, length.out = 101))
choose_k <- function(Z, y) {                              # the formula of 1975, and leave-one-out
  g <- solve(crossprod(Z), crossprod(Z, y - mean(y)))
  s2 <- sum((y - mean(y) - Z %*% g)^2) / (nrow(Z) - ncol(Z) - 1)
  c(formula = ncol(Z) * s2 / sum(g^2), "leave-one-out" = grid[which.min(sapply(grid, function(k) ridge(Z, y, k)$loo))])
}
test_error <- function(rows, k) {                         # RMSE for the cars that were not used
  d <- prepare(rows)
  p <- mean(d$y) + scale(X_all[-rows, ], d$centre, d$length) %*% ridge(d$Z, d$y, k)$g
  sqrt(mean((y_all[-rows] - p)^2))
}
k <- c("least squares" = 0, choose_k(Z, y))
for (name in names(k)) {
  r <- ridge(Z, y, k[[name]])
  cat(sprintf("%-14s k = %.4f, effective number %.2f, leave-one-out %.3f, other cars %.3f\n",
              name, k[[name]], r$size, r$loo, test_error(rows, k[[name]])))
}

# --- Section 5.4: sixteen samples of the same kind ---
errors <- t(sapply(1:16, function(start) {
  rows <- seq(start, length(y_all), by = 16); d <- prepare(rows); k <- choose_k(d$Z, d$y)
  c("least squares" = test_error(rows, 0), formula = test_error(rows, k[[1]]), "leave-one-out" = test_error(rows, k[[2]]))
}))
print(round(apply(errors, 2, function(e) c(mean = mean(e), min = min(e), max = max(e))), 3))
for (name in c("formula", "leave-one-out"))
  cat(name, ": better than least squares in ", sum(errors[, name] < errors[, 1]), ", worse in ",
      sum(errors[, name] > errors[, 1]), " of 16 samples\n", sep = "")

# --- Section 5.5: the same estimate from a package ---
library(MASS)
fit <- lm.ridge(y ~ ., data = data.frame(y = y_all[rows], X_all[rows, ]), lambda = length(rows) * k[["formula"]])
print(round(rbind(package = coef(fit)[-1], "this lesson" = ridge(Z, y, k[["formula"]])$g / d$length), 4))

ks <- 10^seq(-3, 1, length.out = 121)
colours <- c("#0f766e", "#b45309", "#1d4ed8", "#be123c", "#6d28d9", "#334155")
old_par <- par(mfrow = c(1, 2), mar = c(4, 4, 1, 1))
matplot(ks, t(sapply(ks, function(k) ridge(Z, y, k)$g)), type = "l", log = "x", lty = 1:6, lwd = 2, col = colours,
        xlab = "ridge constant k", ylab = "scaled coefficient")
abline(h = 0, col = "#94a3b8"); abline(v = k[["formula"]], lty = 3)
legend("topright", names(d$length), lty = 1:6, lwd = 2, col = colours, cex = 0.8)
loo <- sapply(ks, function(k) ridge(Z, y, k)$loo); other <- sapply(ks, function(k) test_error(rows, k))
plot(ks, loo, type = "l", log = "x", lwd = 2, col = "#0f766e", ylim = range(loo, other),
     xlab = "ridge constant k", ylab = "RMSE, gallons per 100 miles")
lines(ks, other, lwd = 2, lty = 2, col = "#b45309"); abline(v = k[["formula"]], lty = 3)
legend("topleft", c("leave-one-out, 25 cars", "the other 367 cars"), lty = 1:2, lwd = 2, col = c("#0f766e", "#b45309"), cex = 0.8)
par(old_par)
