# Lesson 3.1: What Each Assumption Does. Run from the folder that contains data/auto-mpg.data.

# --- Section 5.1: exact consequences ---
n <- 40
x <- seq(-1, 1, length.out = n)
X <- cbind(1, x)
C <- solve(crossprod(X))
M <- diag(n) - X %*% C %*% t(X)
a <- c(1, 1)                                              # the mean at x0 = 1
lag <- abs(outer(1:n, 1:n, "-"))
spread <- 1 + 0.72 * x; spread <- spread / sqrt(mean(spread^2))
line <- 1 + 2 * x
cases <- list(none   = list(mu = line, V = diag(n), target = 3),
              curve  = list(mu = line + 1.6 * x^2, V = diag(n), target = 4.6),
              spread = list(mu = line, V = diag(spread^2), target = 3),
              serial = list(mu = line, V = 0.72^lag, target = 3))
exact <- sapply(cases, function(s) {
  b <- C %*% t(X) %*% s$mu
  covb <- C %*% t(X) %*% s$V %*% X %*% C                  # Theorem 3.1.1
  s2 <- (sum(diag(M %*% s$V)) + t(s$mu) %*% M %*% s$mu) / (n - 2)   # Theorem 3.1.2
  c(slope_bias = b[2] - 2, slope_SD = sqrt(covb[2, 2]), slope_SE = sqrt(s2 * C[2, 2]),
    mean_bias = sum(a * b) - s$target, mean_SD = sqrt(t(a) %*% covb %*% a), mean_SE = sqrt(s2 * t(a) %*% C %*% a))
})
abs(round(exact, 3))

# --- Section 5.2: coverage by simulation ---
set.seed(2026)
reps <- 20000
q <- qt(0.975, n - 2); h <- c(t(a) %*% C %*% a)
coverage <- function(name) {
  s <- if (name == "skewed") cases$none else cases[[name]]
  eps <- if (name == "skewed") matrix(rexp(reps * n) - 1, reps) else matrix(rnorm(reps * n), reps) %*% chol(s$V)
  new <- if (name == "skewed") rexp(reps) - 1 else rnorm(reps)
  y <- sweep(eps, 2, s$mu, "+")
  b <- y %*% X %*% C
  s2 <- rowSums((y - b %*% t(X))^2) / (n - 2)
  fit <- c(b %*% a); fresh <- s$target + new * (if (name == "spread") spread[n] else 1)
  c(slope = mean(abs(b[, 2] - 2) <= q * sqrt(s2 * C[2, 2])),
    mean = mean(abs(fit - s$target) <= q * sqrt(s2 * h)),
    new_case = mean(abs(fit - fresh) <= q * sqrt(s2 * (1 + h))))
}
round(100 * sapply(c("none", "curve", "spread", "serial", "skewed"), coverage), 1)

# --- Section 5.3: the car model ---
cols <- c("mpg", "cylinders", "displacement", "horsepower", "weight",
          "acceleration", "model_year", "origin", "car_name")
auto <- na.omit(read.table("data/auto-mpg.data", col.names = cols, na.strings = "?"))
model <- lm(I(100 / mpg) ~ I(weight / 1000) + I(horsepower / 100) + I(model_year - 76) + factor(origin), data = auto)
e <- residuals(model); s <- sqrt(mean(e^2))
c(cars = length(e), max_leverage = max(hatvalues(model)), average = mean(hatvalues(model)))
c(skewness = mean(e^3) / s^3, excess_kurtosis = mean(e^4) / s^4 - 3)
cor(e[-1], e[-length(e)])
maker <- sub(" .*", "", auto$car_name)
keep <- maker %in% names(which(table(maker) >= 5))
g <- factor(maker[keep]); tab <- anova(lm(e[keep] ~ g)); m <- table(g)
m0 <- (sum(m) - sum(m^2) / sum(m)) / (nlevels(g) - 1)
c(makers = nlevels(g), cars = sum(m),
  icc = (tab[1, 3] - tab[2, 3]) / (tab[1, 3] + (m0 - 1) * tab[2, 3]))
