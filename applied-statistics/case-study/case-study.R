# Case study: are male Adelie penguins heavier than their partners? (base R only)
# https://easystatisticsacademy.com/applied-statistics/case-study/

## Step 2: import and check
url <- "https://easystatisticsacademy.com/applied-statistics/case-study/adelie-pairs.csv"
d <- read.csv(url, na.strings = "")
dim(d)
colSums(is.na(d))
table(table(paste(d$year, d$nest)))

## Step 3: one row per pair
ok <- d[!is.na(d$sex) & !is.na(d$mass_g), ]
p <- merge(ok[ok$sex == "male", ], ok[ok$sex == "female", ],
           by = c("year", "island", "nest"), suffixes = c("_m", "_f"))
p$diff <- p$mass_g_m - p$mass_g_f
nrow(p)

## Step 5: look at the differences
summary(p$diff)
sd(p$diff)
sum(p$diff > 0)
cor(p$mass_g_m, p$mass_g_f)
hist(p$diff, breaks = seq(-190, 1610, 200))

## Step 6: estimate
t.test(p$mass_g_m, p$mass_g_f, paired = TRUE)
100 * mean(p$diff) / mean(p$mass_g_f)

## Step 7: sensitivity analyses
ci <- function(x) round(c(n = length(x), mean = mean(x), low = t.test(x)$conf.int[1],
                          high = t.test(x)$conf.int[2]))
t(sapply(split(p$diff, p$island), ci))
both <- tapply(d$mass_g, paste(d$year, d$nest), function(m) abs(diff(m)))
left_out <- both[!names(both) %in% paste(p$year, p$nest) & !is.na(both)]
ci(c(p$diff, -left_out))
round(t.test(p$mass_g_m, p$mass_g_f)$conf.int[1:2])
