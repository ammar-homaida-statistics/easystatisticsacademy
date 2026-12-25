import numpy as np
from sklearn.feature_selection import SelectKBest, f_classif
from sklearn.model_selection import StratifiedKFold, cross_val_score
from sklearn.naive_bayes import GaussianNB
from sklearn.pipeline import make_pipeline

rng = np.random.default_rng(140)
X = rng.normal(size=(50, 1000))   # 1000 predictors, all noise
y = np.repeat([0, 1], 25)
folds = StratifiedKFold(5, shuffle=True, random_state=140)

# Wrong: the ten predictors are chosen with all 50 outcomes
X10 = SelectKBest(f_classif, k=10).fit_transform(X, y)
print(cross_val_score(GaussianNB(), X10, y, cv=folds).mean())

# Right: the choice is part of the model and is repeated in every training part
model = make_pipeline(SelectKBest(f_classif, k=10), GaussianNB())
print(cross_val_score(model, X, y, cv=folds).mean())
