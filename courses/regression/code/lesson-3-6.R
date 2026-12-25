# Lesson 3.6: Multicollinearity. Run from the folder that contains data/auto-mpg.data.

# --- Section 5.1: two more size variables ---
cols <- c("mpg", "cylinders", "displacement", "horsepower", "weight",
          "acceleration", "model_year", "origin", "car_name")
auto <- na.omit(read.table("data/auto-mpg.data", col.names = cols, na.strings = "?"))
auto <- transform(auto, use = 100 / mpg, w = weight / 1000, hp = horsepower / 100, year = model_year - 76,
                  Europe = as.numeric(origin == 2), Japan = as.numeric(origin == 3), disp = displacement / 100)
small <- lm(use ~ w + hp + year + Europe + Japan, data = auto)
large <- update(small, . ~ . + disp + cylinders)
vif <- function(m) diag(solve(cor(model.matrix(m)[, -1])))
show <- function(m) round(cbind(coef(summary(m))[-1, 1:2], VIF = vif(m)), 3)
show(small); show(large)
round(c(summary(small)$r.squared, summary(large)$r.squared), 3)
anova(small, large)                                       # displacement and cylinders together

# --- Section 5.2: the weak directions ---
X <- model.matrix(large); C <- solve(crossprod(X)); n <- nrow(X)
ev <- eigen(cor(X[, -1]))                                 # centred predictors, largest eigenvalue first
round(ev$values, 3); round(sqrt(ev$values[1] / ev$values), 1)
setNames(round(ev$vectors[, 7] * sign(ev$vectors[7, 7]), 2), colnames(X)[-1])
c(sum(1 / ev$values), sum(vif(large)))
Z <- sweep(X, 2, sqrt(colSums(X^2)), "/")                 # not centred, with the intercept
e0 <- eigen(crossprod(Z))
share <- prop.table(sweep(e0$vectors^2, 2, e0$values, "/"), 1)   # variance proportions
rownames(share) <- colnames(X)
round(sqrt(e0$values[1] / e0$values), 1); round(t(share[, 8:6]), 2)

# --- Section 5.3: what can be estimated ---
sds <- apply(X[, -1], 2, sd); b <- coef(large); s2 <- sigma(large)^2; tq <- qt(0.975, n - 8)
change <- function(steps) {                               # steps in standard deviations
  a <- setNames(numeric(8), colnames(X)); a[names(steps)] <- steps * sds[names(steps)]
  est <- sum(a * b); se <- sqrt(s2 * drop(t(a) %*% C %*% a))
  c(effect = est, SE = se, lower = est - tq * se, upper = est + tq * se)
}
round(rbind(weight = change(c(w = 1)), horsepower = change(c(hp = 1)),
            displacement = change(c(disp = 1)), cylinders = change(c(cylinders = 1)),
            "all four up" = change(c(w = 1, hp = 1, disp = 1, cylinders = 1)),
            "displ. up, cyl. down" = change(c(disp = 1, cylinders = -1))), 3)
new <- data.frame(w = 4.1, hp = 1.5, year = 0, Europe = 0, Japan = 0, disp = 3.5, cylinders = c(8, 4))
round(sapply(predict(large, new, se.fit = TRUE)[1:2], c), 3)
