x <- 1:10
y <- c(2.1, 3.9, 5.2, 7.4, 7.9, 9.6, 9.8, 11.4, 11.1, 12.0)
fold <- rep(1:5, 2)   # with real data: sample(rep(1:5, length.out = n))

for (degree in 1:3) {
  X <- outer(x, 0:degree, "^")   # columns 1, x, x^2, ...
  fit <- lm.fit(X, y)
  error <- numeric(10)
  for (f in 1:5) {
    test <- fold == f
    b <- lm.fit(X[!test, ], y[!test])$coefficients
    error[test] <- y[test] - X[test, ] %*% b
  }
  h <- hat(X, intercept = FALSE)
  cat(degree, sprintf("%.3f", c(mean(fit$residuals^2), mean(error^2),
                                mean((fit$residuals / (1 - h))^2))), "\n")
}
