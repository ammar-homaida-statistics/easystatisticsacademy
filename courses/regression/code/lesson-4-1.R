# Lesson 4.1: Selection Criteria. Run from the folder that contains data/auto-mpg.data.

# --- Section 5.1: five models, four criteria ---
cols <- c("mpg", "cylinders", "displacement", "horsepower", "weight",
          "acceleration", "model_year", "origin", "car_name")
auto <- na.omit(read.table("data/auto-mpg.data", col.names = cols, na.strings = "?"))
auto <- transform(auto, use = 100 / mpg, w = weight / 1000, hp = horsepower / 100, year = model_year - 76,
                  disp = displacement / 100, cyl = cylinders, acc = acceleration, origin = factor(origin))
terms <- c("w", "hp", "year", "disp", "cyl", "acc", "origin")
n <- nrow(auto)
fit <- function(names) lm(reformulate(if (length(names)) names else "1", "use"), data = auto)
s2_full <- sigma(fit(terms))^2
criteria <- function(names) {
  m <- fit(names); k <- length(coef(m))
  data.frame(model = paste(names, collapse = " "), k = k, R2 = summary(m)$r.squared,
             adjR2 = summary(m)$adj.r.squared, Cp = deviance(m) / s2_full - n + 2 * k,
             AIC = AIC(m), BIC = BIC(m))
}
five <- list("w", c("w", "hp", "year"), c("w", "hp", "year", "origin"),
             c("w", "hp", "year", "disp", "cyl", "origin"), terms)
print(do.call(rbind, lapply(five, criteria)), digits = 5)

# --- Section 5.2: all 128 models ---
subsets <- unlist(lapply(0:7, function(r) combn(terms, r, simplify = FALSE)), recursive = FALSE)
table <- do.call(rbind, lapply(subsets, criteria))
nrow(table)
c(adjR2 = table$model[which.max(table$adjR2)], Cp = table$model[which.min(table$Cp)],
  AIC = table$model[which.min(table$AIC)], BIC = table$model[which.min(table$BIC)])
near <- transform(table, dAIC = round(AIC - min(AIC), 1), dBIC = round(BIC - min(BIC), 1))
head(near[order(near$BIC), c("model", "k", "dAIC", "dBIC")], 5)

# --- Section 5.2: the figure ---
op <- par(mfrow = c(1, 2))
for (d in c("dAIC", "dBIC")) {
  plot(near$k, near[[d]], ylim = c(0, 60), pch = 19, col = rgb(0.1, 0.3, 0.85, 0.45),
       xlab = "number of coefficients", ylab = "distance from the best model", main = substring(d, 2))
  low <- tapply(near[[d]], near$k, min); lines(as.numeric(names(low)), low, col = "#b45309", lwd = 2)
}
par(op)
