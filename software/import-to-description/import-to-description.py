# From import to description in Python (pandas)
# https://easystatisticsacademy.com/software/import-to-description/

## Step 1: import
import pandas as pd

url = "https://easystatisticsacademy.com/software/import-to-description/study-habits.csv"
raw = pd.read_csv(url)

## Step 2: check
print(raw.shape)
print(raw.dtypes)
print(raw.isna().sum())
print(raw["hours"].describe())
print(raw["mode"].value_counts())
print(raw["id"].duplicated().sum())

## Step 3: clean
d = raw.copy()
d["hours"] = d["hours"].mask(d["hours"] == -99)
d["mode"] = d["mode"].str.strip().str.lower()
d = d.drop_duplicates()
assert d["id"].is_unique and d["mode"].isin(["campus", "online"]).all()
print(d.shape)
print(d.isna().sum())

## Step 4: describe one variable
x = d["score"].dropna()
print(len(x), x.mean(), x.std())
print(x.quantile([0, .25, .5, .75, 1]))

## Step 5: describe groups
print(d.groupby("mode")["score"].agg(["count", "mean", "std", "median"]).round(2))

## Step 6: save
d.to_csv("study-habits-clean.csv", index=False)
print(pd.__version__)
