# Step 1: one constant for every case: the mean or the median?
y <- c(2, 3, 3, 4, 18)
for (name in c("mean", "median")) {
  guess <- match.fun(name)(y)
  cat(name, guess, sprintf("MSE %.1f", mean((y - guess)^2)),
      sprintf("MAE %.1f", mean(abs(y - guess))), "\n")
}

# Step 2: monthly sales, a model, and "same as last month"
sales <- c(97, 100, 104, 109, 111, 116, 121, 123, 128, 134, 137, 141, 146)
model <- c(106, 98, 115, 105, 122, 114, 130, 121, 140, 130, 148, 139)
actual <- sales[-1]
last <- sales[-length(sales)]
r2 <- 1 - sum((actual - model)^2) / sum((actual - mean(actual))^2)
mae_model <- mean(abs(actual - model))
mae_last <- mean(abs(actual - last))
cat(sprintf("R2 %.2f", r2), sprintf("MAE model %.2f", mae_model), sprintf("MAE last month %.2f", mae_last), "\n")
cat(sprintf("skill %.2f", 1 - mae_model / mae_last), "\n")
