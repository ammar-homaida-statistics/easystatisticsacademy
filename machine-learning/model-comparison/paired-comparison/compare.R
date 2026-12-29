both <- 155; only_a <- 5; only_b <- 15; none <- 25   # 200 test cases
n <- both + only_a + only_b + none
a <- (both + only_a) / n
b <- (both + only_b) / n
d <- b - a

paired <- sqrt(((only_a + only_b) / n - d^2) / n)
separate <- sqrt(a * (1 - a) / n + b * (1 - b) / n)
cat(sprintf("accuracy %.3f %.3f difference %.3f\n", a, b, d))
for (name in c("paired", "as if separate")) {
  se <- if (name == "paired") paired else separate
  cat(sprintf("%s: SE %.4f, 95%% CI %.3f to %.3f\n", name, se, d - 1.96 * se, d + 1.96 * se))
}
p <- binom.test(only_a, only_a + only_b, 0.5)$p.value
cat(sprintf("exact McNemar p = %.3f\n", p))
