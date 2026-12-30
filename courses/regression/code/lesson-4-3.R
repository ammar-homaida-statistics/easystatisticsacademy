# Lesson 4.3: The Bias-Variance Tradeoff. Run from the folder that contains data/auto-mpg.data.

# --- Section 5.1: bias and variance of nine models ---
cols <- c("mpg", "cylinders", "displacement", "horsepower", "weight",
          "acceleration", "model_year", "origin", "car_name")
auto <- na.omit(read.table("data/auto-mpg.data", col.names = cols, na.strings = "?"))
hp <- sort(auto$horsepower)

# The curve and sigma come from a fit to the cars. From here on we treat them as the truth.
fit <- lm(mpg ~ I(1 / horsepower), data = auto)
b <- unname(coef(fit)); sigma <- summary(fit)$sigma
cat(sprintf("true mean = %.3f + %.1f / horsepower, sigma = %.3f\n", b[1], b[2], sigma))

truth <- function(x) b[1] + b[2] / x
basis <- function(x, degree) outer((x - 100) / 50, 0:degree, `^`)     # powers of the scaled horsepower

parts <- function(x, degree) {                            # average squared bias and variance at the cars in x
  Q <- qr.Q(qr(basis(x, degree))); m <- truth(x)
  c(mean((m - Q %*% crossprod(Q, m))^2), sigma^2 * (degree + 1) / length(x))
}

sizes <- list("14" = hp[seq(15, 392, 28)], "56" = hp[seq(4, 392, 7)], "392" = hp)   # evenly spread through the sorted cars
table <- do.call(cbind, lapply(names(sizes), function(n) {
  p <- t(sapply(0:8, function(d) parts(sizes[[n]], d)))
  setNames(data.frame(p, rowSums(p)), paste0(c("bias2_", "var_", "sum_"), n))
}))
rownames(table) <- 0:8
print(round(table, 3))
cat("smallest sum at degree", sapply(names(sizes), function(n) which.min(table[[paste0("sum_", n)]]) - 1), "\n")

# --- Section 5.2: one car at a time ---
x <- sizes[["56"]]
at <- function(point, degree) {                           # bias and standard deviation of the fitted value
  X <- basis(x, degree)
  a <- drop(basis(point, degree) %*% solve(crossprod(X), t(X)))        # fitted value = a'y
  c(sum(a * truth(x)) - truth(point), sigma * sqrt(sum(a^2)))
}
for (point in c(100, 220)) for (degree in c(1, 3, 6)) {
  v <- at(point, degree)
  cat(sprintf("%.0f hp, degree %d: bias %6.2f, sd %5.2f, bias^2 + variance %6.2f\n", point, degree, v[1], v[2], sum(v^2)))
}

# --- Section 5.3: choosing the degree from one sample ---
set.seed(154)
Q <- lapply(0:8, function(d) qr.Q(qr(basis(x, d))))
h <- sapply(Q, function(q) rowSums(q^2))
result <- replicate(20000, {
  y <- truth(x) + rnorm(length(x), 0, sigma)
  fits <- sapply(Q, function(q) q %*% crossprod(q, y))
  loo <- colMeans(((y - fits) / (1 - h))^2)               # leave-one-out error (Lesson 4.2)
  miss <- colMeans((fits - truth(x))^2)                   # distance from the true curve
  c(which.min(loo) - 1, miss[which.min(loo)], miss[4])
})
cat("share of samples for degrees 0 to 8:", round(tabulate(result[1, ] + 1, 9) / 20000, 3), "\n")
cat(sprintf("average squared distance from the true curve: chosen %.2f, always degree 3 %.2f\n",
            mean(result[2, ]), mean(result[3, ])))

old <- par(mfrow = c(1, 3), mar = c(4, 4, 3, 1))
for (n in names(sizes)) {
  s <- t(as.matrix(table[2:8, paste0(c("bias2_", "var_"), n)]))
  barplot(s, col = c("#1d4ed8", "#f59e0b"), xlab = "degree of the polynomial", ylim = c(0, 18),
          ylab = "average over the cars", main = paste0("n = ", n, ", best degree ", which.min(table[[paste0("sum_", n)]]) - 1),
          legend.text = if (n == "14") c("squared bias", "variance"))
}
par(old)
