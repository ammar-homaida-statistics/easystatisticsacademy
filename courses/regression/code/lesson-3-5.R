# Lesson 3.5: Correlated Errors. Run from the folder that contains data/auto-mpg.data.

# --- Section 5.1: cars from the same maker ---
cols <- c("mpg", "cylinders", "displacement", "horsepower", "weight",
          "acceleration", "model_year", "origin", "car_name")
auto <- na.omit(read.table("data/auto-mpg.data", col.names = cols, na.strings = "?"))
auto <- transform(auto, use = 100 / mpg, w = weight / 1000, hp = horsepower / 100,
                  year = model_year - 76, region = factor(origin))
model <- lm(use ~ w + hp + year + region, data = auto)
X <- model.matrix(model); n <- nrow(X); k <- ncol(X); e <- residuals(model); C <- solve(crossprod(X))
maker <- sub(" .*", "", auto$car_name)
spelling <- c(chevroelt = "chevrolet", chevy = "chevrolet", maxda = "mazda", toyouta = "toyota",
              vokswagen = "volkswagen", vw = "volkswagen", mercedes = "mercedes-benz")
wrong <- maker %in% names(spelling); maker[wrong] <- spelling[maker[wrong]]
g <- factor(maker); G <- nlevels(g); m <- table(g)
cluster_se <- function(scores, C)                         # sum the scores within each maker first
  sqrt(G / (G - 1) * (n - 1) / (n - k) * diag(C %*% crossprod(rowsum(scores, g)) %*% C))
usual <- sqrt(diag(vcov(model))); robust <- cluster_se(X * e, C)
hc3 <- sqrt(diag(C %*% crossprod(X * (e / (1 - hatvalues(model)))) %*% C))
c(makers = G, cars = n, largest = max(m), single = sum(m == 1))
round(cbind(estimate = coef(model), usual, HC3 = hc3, cluster = robust, ratio = robust / usual), 3)
round(qt(0.975, c(G - 1, n - k)), 3)
# With the sandwich package: sqrt(diag(sandwich::vcovCL(model, cluster = g)))

# --- Section 5.2: generalized least squares with one correlation per maker ---
ms <- anova(lm(e ~ g))$"Mean Sq"
m0 <- (n - sum(m^2) / n) / (G - 1)
rho <- (ms[1] - ms[2]) / (ms[1] + (m0 - 1) * ms[2]); round(rho, 3)
R <- ifelse(outer(maker, maker, "=="), rho, 0); diag(R) <- 1
Ri <- solve(R); Cg <- solve(t(X) %*% Ri %*% X)
bg <- drop(Cg %*% t(X) %*% Ri %*% auto$use); eg <- drop(auto$use - X %*% bg)
model_se <- sqrt(sum(eg * Ri %*% eg) / (n - k) * diag(Cg))
round(cbind(OLS = coef(model), cluster = robust, GLS = bg, GLS_usual = model_se,
            GLS_cluster = cluster_se(X * drop(Ri %*% eg), Cg)), 3)

# --- Section 5.3: the same correlation, three designs ---
n <- 40; rho <- 0.6; time <- 0:(n - 1)
R <- rho^abs(outer(time, time, "-"))                      # AR(1) errors with variance 1
designs <- list(trend = time / (n - 1), "before/after" = as.numeric(time >= n / 2), alternating = time %% 2)
round(t(sapply(designs, function(x) {
  X <- cbind(1, x); C <- solve(crossprod(X))
  true <- sqrt((C %*% t(X) %*% R %*% X %*% C)[2, 2])
  s2 <- sum(diag(R - X %*% C %*% t(X) %*% R)) / (n - 2)   # mean of the usual variance estimate
  reported <- sqrt(s2 * C[2, 2])
  c(true_SD = true, reported_SE = reported, ratio = true / reported,
    SD_of_GLS = sqrt(solve(t(X) %*% solve(R, X))[2, 2]))
})), 3)
