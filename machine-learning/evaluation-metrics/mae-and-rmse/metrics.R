# Prices of five flats (thousand dollars) that no model has seen
actual <- c(10, 12, 14, 16, 18)
a      <- c(12, 10, 16, 14, 20)
b      <- c(10, 12, 14, 16, 25)
base   <- rep(15, 5)               # mean price in the training data

scores <- function(actual, predicted, base) {
  e <- actual - predicted
  c(MAE = mean(abs(e)), RMSE = sqrt(mean(e^2)),
    R2 = 1 - sum(e^2) / sum((actual - base)^2))
}
round(rbind(A = scores(actual, a, base),
            B = scores(actual, b, base),
            baseline = scores(actual, base, base)), 2)
