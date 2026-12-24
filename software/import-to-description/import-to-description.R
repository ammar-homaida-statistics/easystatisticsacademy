# From import to description in R (base R only)
# https://easystatisticsacademy.com/software/import-to-description/

## Step 1: import
url <- "https://easystatisticsacademy.com/software/import-to-description/study-habits.csv"
raw <- read.csv(url)

## Step 2: check
dim(raw)
str(raw)
colSums(is.na(raw))
summary(raw$hours)
table(raw$mode)
sum(duplicated(raw$id))

## Step 3: clean
d <- raw
d$hours[d$hours == -99] <- NA
d$mode <- tolower(trimws(d$mode))
d <- d[!duplicated(d), ]
stopifnot(!anyDuplicated(d$id), all(d$mode %in% c("campus", "online")))
dim(d)
colSums(is.na(d))

## Step 4: describe one variable
x <- d$score[!is.na(d$score)]
c(n = length(x), mean = mean(x), sd = sd(x))
quantile(x, c(0, .25, .5, .75, 1))

## Step 5: describe groups
describe <- function(v) {
  v <- v[!is.na(v)]
  c(n = length(v), mean = mean(v), sd = sd(v), median = median(v))
}
round(t(sapply(split(d$score, d$mode), describe)), 2)

## Step 6: save
write.csv(d, "study-habits-clean.csv", row.names = FALSE)
R.version.string
