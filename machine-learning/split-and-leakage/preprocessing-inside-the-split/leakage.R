set.seed(140)
x <- matrix(rnorm(50 * 1000), 50)   # 1000 predictors, all noise
y <- rep(0:1, each = 25)
fold <- c(sample(rep(1:5, 5)), sample(rep(1:5, 5)))

top10 <- function(x, y) {
  t <- apply(x, 2, function(v) abs(t.test(v ~ y, var.equal = TRUE)$statistic))
  order(-t)[1:10]
}
classify <- function(train, y, new) {   # nearest class mean
  a <- colMeans(train[y == 0, ])
  b <- colMeans(train[y == 1, ])
  as.integer(colSums((t(new) - b)^2) < colSums((t(new) - a)^2))
}

# Wrong: the ten predictors are chosen with all 50 outcomes
s <- top10(x, y)
hit <- logical(50)
for (f in 1:5) {
  te <- fold == f
  hit[te] <- classify(x[!te, s], y[!te], x[te, s]) == y[te]
}
mean(hit)

# Right: the choice is repeated in every training part
for (f in 1:5) {
  te <- fold == f
  s <- top10(x[!te, ], y[!te])
  hit[te] <- classify(x[!te, s], y[!te], x[te, s]) == y[te]
}
mean(hit)
