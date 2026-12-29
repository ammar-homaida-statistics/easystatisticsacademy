import numpy as np
from scipy import stats

both, only_a, only_b, none = 155, 5, 15, 25      # 200 test cases
n = both + only_a + only_b + none
a, b = (both + only_a) / n, (both + only_b) / n
d = b - a

paired = np.sqrt(((only_a + only_b) / n - d**2) / n)
separate = np.sqrt(a * (1 - a) / n + b * (1 - b) / n)
print(f"accuracy {a:.3f} {b:.3f} difference {d:.3f}")
for name, se in (("paired", paired), ("as if separate", separate)):
    print(f"{name}: SE {se:.4f}, 95% CI {d - 1.96 * se:.3f} to {d + 1.96 * se:.3f}")
p = stats.binomtest(only_a, only_a + only_b, 0.5).pvalue
print(f"exact McNemar p = {p:.3f}")
