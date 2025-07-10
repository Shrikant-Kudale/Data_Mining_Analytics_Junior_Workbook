"""Day 10 - Pearson, Spearman and Chi-square tests."""
import numpy as np
import pandas as pd
from scipy import stats

rng = np.random.default_rng(10)
hours = rng.uniform(1, 10, 40)
score = 40 + 5 * hours + rng.normal(0, 5, 40)
exp_curve = np.exp(hours / 3) + rng.normal(0, 0.5, 40)   # monotonic but non-linear

# Pearson: linear relationship
r, p_r = stats.pearsonr(hours, score)
print(f"Pearson hours~score  r={r:.3f} p={p_r:.4g}")
manual_r = np.cov(hours, score, ddof=1)[0, 1] / (hours.std(ddof=1) * score.std(ddof=1))
print("Manual Pearson r:", round(manual_r, 3))

# Spearman vs Pearson on monotonic non-linear data
print("Pearson  hours~exp :", round(stats.pearsonr(hours, exp_curve)[0], 3))
rho, p_s = stats.spearmanr(hours, exp_curve)
print(f"Spearman hours~exp rho={rho:.3f} p={p_s:.4g}")

# Spearman equals Pearson computed on ranks
ranks_x, ranks_y = stats.rankdata(hours), stats.rankdata(exp_curve)
print("Pearson on ranks   :", round(stats.pearsonr(ranks_x, ranks_y)[0], 3))

# Chi-square test of independence on categorical data
data = pd.DataFrame({
    "gender": ["M"] * 60 + ["F"] * 40,
    "plays_chess": ["yes"] * 25 + ["no"] * 35 + ["yes"] * 10 + ["no"] * 30,
})
table = pd.crosstab(data["gender"], data["plays_chess"])
print("\nObserved table:\n", table)
chi2, p, dof, expected = stats.chi2_contingency(table, correction=False)
print(f"chi2={chi2:.3f} dof={dof} p={p:.4f}")
exp_df = pd.DataFrame(expected, index=table.index, columns=table.columns)
print("Expected counts:\n", exp_df.round(2))
manual_chi2 = (((table.values - expected) ** 2) / expected).sum()
print("Manual chi2:", round(float(manual_chi2), 3))
print("Reject independence at 0.05?", p < 0.05)
