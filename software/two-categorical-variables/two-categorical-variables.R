# Two categorical variables in R (base R only)
# https://easystatisticsacademy.com/software/two-categorical-variables/

## Step 1: load and count
url <- "https://easystatisticsacademy.com/software/two-categorical-variables/mentoring.csv"
d <- read.csv(url, na.strings = "")
table(d$program, d$passed, useNA = "ifany")
d <- d[!is.na(d$passed), ]

## Step 2: table and percentages
d$passed <- factor(d$passed, levels = c("yes", "no"))
tab <- table(d$program, d$passed)
tab
round(100 * prop.table(tab, margin = 1), 1)

## Step 3: difference and ratio with intervals
x <- unname(tab[, "yes"])
n <- unname(rowSums(tab))
p <- x / n
w1 <- prop.test(x[1], n[1], correct = FALSE)$conf.int   # Wilson interval, mentoring
w2 <- prop.test(x[2], n[2], correct = FALSE)$conf.int   # Wilson interval, regular
rd <- p[1] - p[2]
rd_ci <- rd + c(-sqrt((p[1] - w1[1])^2 + (w2[2] - p[2])^2),
                sqrt((w1[2] - p[1])^2 + (p[2] - w2[1])^2))
round(100 * c(difference = rd, low = rd_ci[1], high = rd_ci[2]), 1)

rr <- p[1] / p[2]
se <- sqrt(sum(1 / x - 1 / n))
rr_ci <- exp(log(rr) + c(-1, 1) * qnorm(0.975) * se)
round(c(ratio = rr, low = rr_ci[1], high = rr_ci[2]), 2)

## Step 4: test
test <- chisq.test(tab, correct = FALSE)
test$expected
test
fisher.test(tab)$p.value

## Step 5: numbers for the report
sprintf("difference %.1f points, 95%% CI %.1f to %.1f, chi-square(%d) = %.2f, p = %.3f",
        100 * rd, 100 * rd_ci[1], 100 * rd_ci[2],
        as.integer(test$parameter), test$statistic, test$p.value)
