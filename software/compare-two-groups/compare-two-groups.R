# Comparing two groups in R (base R only)
# https://easystatisticsacademy.com/software/compare-two-groups/

## Step 1: load and count
url <- "https://easystatisticsacademy.com/software/compare-two-groups/study-habits-clean.csv"
d <- read.csv(url)
table(d$mode, is.na(d$score))
d <- d[!is.na(d$score), ]

## Step 2: plot the values
stripchart(score ~ mode, data = d, vertical = TRUE,
           method = "stack", pch = 19, ylab = "Exam score")
tapply(d$score, d$mode, range)

## Step 3: Welch test and confidence interval
result <- t.test(score ~ mode, data = d)
result

## Step 4: effect size
g <- split(d$score, d$mode)
n <- lengths(g)
s <- sapply(g, sd)
diff <- mean(g$campus) - mean(g$online)
sp <- sqrt(sum((n - 1) * s^2) / (sum(n) - 2))
hedges <- diff / sp * (1 - 3 / (4 * sum(n) - 9))
round(c(difference = diff, pooled_sd = sp, d = diff / sp, g = hedges), 2)

## Step 5: numbers for the report
sprintf("difference %.1f, 95%% CI %.1f to %.1f, t(%.2f) = %.2f, p = %.3f",
        diff, result$conf.int[1], result$conf.int[2],
        result$parameter, result$statistic, result$p.value)
R.version.string
