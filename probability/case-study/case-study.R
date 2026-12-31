# Case study: horse-kick deaths and the Poisson model (R)

## Step 2
url <- "https://easystatisticsacademy.com/probability/case-study/horse-kicks.csv"
d <- read.csv(url)
dim(d)
sum(d$deaths)
table(d$deaths)

## Step 3
m <- mean(d$deaths)
round(c(mean = m, variance = var(d$deaths), ratio = var(d$deaths) / m), 3)

## Step 5
n <- nrow(d)
expected <- n * c(dpois(0:3, m), 1 - ppois(3, m))
data.frame(deaths = c("0", "1", "2", "3", "4+"),
           observed = as.vector(table(d$deaths)),
           expected = round(expected, 1))

## Step 6
D <- sum((d$deaths - m)^2) / m
round(c(D = D, df = n - 1, p = 1 - pchisq(D, n - 1)), 3)
set.seed(157)
power <- function(ratio) {
  y <- matrix(rnbinom(10000 * n, size = m / (ratio - 1), mu = m), ncol = n)
  mean(apply(y, 1, var) * (n - 1) / rowMeans(y) > qchisq(0.95, n - 1))
}
round(sapply(c(1.1, 1.2, 1.3), power), 2)

## Step 7
part <- function(data, group) {
  total <- tapply(data$deaths, data[[group]], sum)
  x <- sum((total - mean(total))^2) / mean(total)
  c(chisq = x, df = length(total) - 1, p = 1 - pchisq(x, length(total) - 1))
}
tapply(d$deaths, factor(d$corps, unique(d$corps)), sum)
round(rbind(corps = part(d, "corps"), year = part(d, "year")), 3)

## Step 8
ten <- subset(d, standard == "yes")
m10 <- mean(ten$deaths)
table(ten$deaths)
round(c(mean = m10, variance = var(ten$deaths)), 3)
round(200 * c(dpois(0:3, m10), 1 - ppois(3, m10)), 1)
round(rbind(corps = part(ten, "corps"), year = part(ten, "year")), 3)

## Step 9
p4 <- 1 - ppois(3, m)
round(c(one = p4, any = 1 - (1 - p4)^n), 4)
round(as.numeric(poisson.test(sum(d$deaths), n)$conf.int), 2)
