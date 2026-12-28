# Lesson 4.2: Cross-Validation. Run from the folder that contains data/auto-mpg.data.

# --- Section 5.1: every fold from one fit ---
cols <- c("mpg", "cylinders", "displacement", "horsepower", "weight",
          "acceleration", "model_year", "origin", "car_name")
auto <- na.omit(read.table("data/auto-mpg.data", col.names = cols, na.strings = "?"))
auto <- transform(auto, use = 100 / mpg, w = weight / 1000, hp = horsepower / 100, year = model_year - 76,
                  disp = displacement / 100, cyl = cylinders, acc = acceleration, origin = factor(origin))
terms <- c("w", "hp", "year", "disp", "cyl", "acc", "origin")
n <- nrow(auto)
fit <- function(names, data = auto) lm(reformulate(if (length(names)) names else "1", "use"), data = data)
cv <- function(m, fold) {                                 # mean squared error of the cases left out
  e <- resid(m); Q <- qr.Q(m$qr)
  sum(sapply(split(seq_along(e), fold), function(D)
    sum(solve(diag(length(D)) - tcrossprod(Q[D, , drop = FALSE]), e[D])^2))) / length(e)
}
loo <- function(m) mean((resid(m) / (1 - hatvalues(m)))^2)

set.seed(42)
splits <- replicate(100, sample(rep(1:10, length.out = n)), simplify = FALSE)
five <- list("w", c("w", "hp", "year"), c("w", "hp", "year", "origin"),
             c("w", "hp", "year", "disp", "cyl", "origin"), terms)
print(do.call(rbind, lapply(five, function(names) {
  m <- fit(names); tenfold <- sapply(splits, function(s) cv(m, s))
  data.frame(model = paste(names, collapse = " "), k = length(coef(m)), data = mean(resid(m)^2),
             LOO = loo(m), tenfold = mean(tenfold), lowest = min(tenfold), highest = max(tenfold))
})), digits = 4)

# --- Section 5.2: choosing among 128 models, and the price of the choice ---
subsets <- unlist(lapply(0:7, function(r) combn(terms, r, simplify = FALSE)), recursive = FALSE)
models <- lapply(subsets, fit)
left_out <- sapply(models, loo)
for (i in order(left_out)[1:4]) cat(sprintf("%.4f  %s\n", left_out[i], paste(subsets[[i]], collapse = " ")))
winners <- sapply(splits[1:20], function(s) which.min(sapply(models, cv, fold = s)))
length(unique(winners))

loss <- function(m) (resid(m) / (1 - hatvalues(m)))^2     # squared error of each car when it is left out
d <- loss(fit(five[[2]])) - loss(fit(five[[5]]))
c(difference = mean(d), se = sd(d) / sqrt(n))

recipe <- function(fold) mean(unlist(lapply(1:10, function(f) {   # repeat the whole choice inside every fold
  inside <- auto[fold != f, ]; outside <- auto[fold == f, ]
  inner <- lapply(subsets, fit, data = inside)
  best <- inner[[which.min(sapply(inner, loo))]]
  (outside$use - predict(best, outside))^2
})))
c(smallest = min(left_out), recipe = mean(sapply(splits[1:20], recipe)))

# --- Section 5.3: folds that respect the question ---
maker <- sub(" .*", "", auto$car_name)
spelling <- c(chevroelt = "chevrolet", chevy = "chevrolet", maxda = "mazda", toyouta = "toyota",
              vokswagen = "volkswagen", vw = "volkswagen", mercedes = "mercedes-benz")
wrong <- maker %in% names(spelling); maker[wrong] <- spelling[maker[wrong]]
forward <- function(names) unlist(lapply(76:82, function(a) {     # fit to the years before, predict the next year
  new <- auto[auto$model_year == a, ]
  new$use - predict(fit(names, auto[auto$model_year < a, ]), new)
}))
for (names in five[c(2, 5)]) {
  m <- fit(names); e <- forward(names)
  cat(sprintf("%s: single cars %.4f, whole makers %.4f, next year %.4f\n",
              paste(names, collapse = " "), loo(m), cv(m, maker), mean(e^2)))
}
cat("cars predicted one year ahead:", length(e), "\n")

errors <- sapply(five[-1], function(names) {
  m <- fit(names); c(mean(resid(m)^2), loo(m), cv(m, maker))
})
matplot(t(errors), type = "b", pch = c(16, 15, 18), lty = 1, col = c("#64748b", "#1d4ed8", "#b45309"), xaxt = "n",
        xlab = "", ylab = "mean squared error", ylim = c(0.31, 0.37))
axis(1, 1:4, c("w, hp, year", "+ origin", "+ disp, cyl", "+ acc"))
legend("topleft", c("same data", "single cars left out", "whole makers left out"), pch = c(16, 15, 18),
       col = c("#64748b", "#1d4ed8", "#b45309"), bty = "n")
