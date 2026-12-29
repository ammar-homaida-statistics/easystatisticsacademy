# Comparing several groups in R (base R only)
# https://easystatisticsacademy.com/software/compare-several-groups/

## Step 1: load and look
url <- "https://easystatisticsacademy.com/software/compare-several-groups/study-methods.csv"
d <- read.csv(url)
d$method <- factor(d$method, levels = c("reread", "notes", "quiz"))
d <- d[!is.na(d$score), ]
s <- split(d$score, d$method)
round(rbind(n = lengths(s), mean = sapply(s, mean), sd = sapply(s, sd)), 2)
boxplot(score ~ method, data = d)

## Step 2: one-way ANOVA
fit <- aov(score ~ method, data = d)
summary(fit)

## Step 3: check the assumptions, then Welch's version
plot(fitted(fit), resid(fit)); abline(h = 0)
qqnorm(resid(fit)); qqline(resid(fit))
round(range(rstandard(fit)), 2)
w <- oneway.test(score ~ method, data = d)
sprintf("Welch: F = %.2f, df = %.0f and %.1f, p = %.4f",
        w$statistic, w$parameter[1], w$parameter[2], w$p.value)

## Step 4: which groups differ?
round(TukeyHSD(fit)$method, 3)

## Step 5: numbers for the report
a <- summary(fit)[[1]]
ss <- a[["Sum Sq"]]
eta2 <- ss[1] / sum(ss)
omega2 <- (ss[1] - a$Df[1] * a[["Mean Sq"]][2]) / (sum(ss) + a[["Mean Sq"]][2])
sprintf("F(%d, %d) = %.2f, p = %.4f, eta squared %.2f, omega squared %.2f",
        a$Df[1], a$Df[2], a[["F value"]][1], a[["Pr(>F)"]][1], eta2, omega2)
