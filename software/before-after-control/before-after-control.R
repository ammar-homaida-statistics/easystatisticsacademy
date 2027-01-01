# Before and after with a control group in R (base R only)
# https://easystatisticsacademy.com/software/before-after-control/

## Step 1: load and look
url <- "https://easystatisticsacademy.com/software/before-after-control/reading.csv"
d <- read.csv(url)
table(d$group, missing_after = is.na(d$after))
d <- d[complete.cases(d), ]
d$group <- factor(d$group, levels = c("control", "course"))
d$change <- d$after - d$before
by_group <- split(d, d$group)
columns <- c("before", "after", "change")
round(t(sapply(by_group, function(g) colMeans(g[columns]))), 1)
round(t(sapply(by_group, function(g) sapply(g[columns], sd))), 1)
round(sapply(by_group, function(g) cor(g$before, g$after)), 2)

## Step 2: the change within each group
within <- sapply(by_group, function(g) {
  t <- t.test(g$after, g$before, paired = TRUE)
  c(change = mean(g$change), low = t$conf.int[1], high = t$conf.int[2], p = t$p.value)
})
round(t(within)[, 1:3], 2)
signif(within["p", ], 2)

## Step 3: compare the groups
after_only <- lm(after ~ group, data = d)
change <- lm(change ~ group, data = d)
ancova <- lm(after ~ before + group, data = d)
effect <- function(fit) c(coef(summary(fit))["groupcourse", 1:2],
                          confint(fit)["groupcourse", ], p = coef(summary(fit))["groupcourse", 4])
round(rbind(after_only = effect(after_only), change = effect(change), ancova = effect(ancova)), 3)
round(coef(ancova), 3)

## Step 4: check the model
slopes <- lm(after ~ before * group, data = d)
round(coef(summary(slopes))["before:groupcourse", c(1, 2, 4)], 3)
round(tapply(residuals(ancova), d$group, sd), 1)
round(range(rstudent(ancova)), 2)

## Step 5: numbers for the report
at <- data.frame(before = mean(d$before), group = c("control", "course"))
round(cbind(before = at$before, predict(ancova, at, interval = "confidence")), 1)
e <- effect(ancova)
sprintf("difference %.1f words per minute (95%% CI %.1f to %.1f), p = %.3f", e[1], e[3], e[4], e[5])
