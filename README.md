# Data-Mining-Analytics-Junior-Workbook

A 31-day, undergraduate-level workbook on **Data Mining & Exploratory Analytics** (July 1 – July 31, 2025). Every day has a concept guide, a short standalone Python lab with inline synthetic data, and a metadata file.

## What you will learn

CRISP-DM · data cleaning · outlier detection · scaling and binning · similarity measures · correlation · PCA · OLAP · Apriori and FP-Growth · sequential patterns · decision-tree splitting (entropy, Gini, gain ratio) · KNN · classifier evaluation · imbalanced data · K-Means, K-Medoids, hierarchical and DBSCAN clustering · anomaly detection · TF-IDF · RFM segmentation · a capstone pipeline.

## Repository layout

```
Data-Mining-Analytics-Junior-Workbook/
├── README.md
├── repo_metadata.json
├── backdate_commit_pipeline.py
├── requirements.txt
└── Day-01/ ... Day-31/
    ├── README.md        # concepts, formulas, library examples, exercises
    ├── mining_lab.py    # standalone lab (synthetic data inline)
    └── metadata.json    # day, date, topic, commit_messages
```

## Quick start

```bash
pip install -r requirements.txt
cd Day-01
python mining_lab.py
```

## Curriculum

| Day | Date | Topic |
|---|---|---|
| 01 | 2025-07-01 | [Knowledge Discovery in Databases (KDD) & CRISP-DM Lifecycle](Day-01/README.md) |
| 02 | 2025-07-02 | [Attribute Types — Nominal, Ordinal, Interval & Ratio Scales](Day-02/README.md) |
| 03 | 2025-07-03 | [Descriptive Statistics — Mean, Median, Mode, Variance, Skewness & Kurtosis (`pandas`)](Day-03/README.md) |
| 04 | 2025-07-04 | [Data Cleaning — Handling Missing Values (MCAR, MAR, Imputation Strategies)](Day-04/README.md) |
| 05 | 2025-07-05 | [Outlier Detection — IQR Tukey Fences & Z-Score Filtering (`scipy.stats`)](Day-05/README.md) |
| 06 | 2025-07-06 | [Data Transformation — Min-Max Normalization, Z-Score Standardization & Log Scaling](Day-06/README.md) |
| 07 | 2025-07-07 | [Discretization & Binning — Equal-Width, Equal-Frequency & Quantile Cuts (`pandas.qcut`)](Day-07/README.md) |
| 08 | 2025-07-08 | [Similarity & Dissimilarity Measures — Euclidean, Manhattan, Minkowski & Cosine](Day-08/README.md) |
| 09 | 2025-07-09 | [Binary & Set Similarity — Jaccard Coefficient & Hamming Distance](Day-09/README.md) |
| 10 | 2025-07-10 | [Correlation Analysis — Pearson's $r$, Spearman's Rank $\rho$ & Chi-Square $\chi^2$ Test](Day-10/README.md) |
| 11 | 2025-07-11 | [Dimensionality Reduction Intuition — Variance Threshold & PCA Basics (`sklearn.decomposition`)](Day-11/README.md) |
| 12 | 2025-07-12 | [Data Warehousing Basics — OLAP Cubes, Roll-Up, Drill-Down, Slice & Dice (`pandas.pivot_table`)](Day-12/README.md) |
| 13 | 2025-07-13 | [Market Basket Analysis — Support, Confidence & Lift Formulas](Day-13/README.md) |
| 14 | 2025-07-14 | [Apriori Algorithm — Frequent Itemset Generation & Pruning Principle](Day-14/README.md) |
| 15 | 2025-07-15 | [FP-Growth Intuition — FP-Tree Compression Without Candidate Generation](Day-15/README.md) |
| 16 | 2025-07-16 | [Sequential Pattern Mining — GSP & Customer Purchase Sequence Discovery](Day-16/README.md) |
| 17 | 2025-07-17 | [Classification Foundations — Entropy & Information Gain (ID3 Split Criterion)](Day-17/README.md) |
| 18 | 2025-07-18 | [Gini Impurity & Gain Ratio (CART & C4.5 Decision Tree Splitting)](Day-18/README.md) |
| 19 | 2025-07-19 | [Decision Tree Overfitting, Pre-Pruning & Cost-Complexity Post-Pruning (`sklearn.tree`)](Day-19/README.md) |
| 20 | 2025-07-20 | [Rule-Based Classification — Sequential Covering & RIPPER/1R Rules](Day-20/README.md) |
| 21 | 2025-07-21 | [Instance-Based Mining — K-Nearest Neighbors (KNN) & KD-Tree Basics (`sklearn.neighbors`)](Day-21/README.md) |
| 22 | 2025-07-22 | [Classifier Evaluation — Confusion Matrix, Precision, Recall, F1 & ROC-AUC](Day-22/README.md) |
| 23 | 2025-07-23 | [Handling Imbalanced Datasets — Undersampling, Oversampling & Class Weights](Day-23/README.md) |
| 24 | 2025-07-24 | [Partitioning Clustering — K-Means Algorithm & Elbow Method (`sklearn.cluster`)](Day-24/README.md) |
| 25 | 2025-07-25 | [K-Medoids (PAM) & Cluster Validation Metrics (Silhouette & Davies-Bouldin)](Day-25/README.md) |
| 26 | 2025-07-26 | [Hierarchical Clustering — Agglomerative Single, Complete & Ward Linkage](Day-26/README.md) |
| 27 | 2025-07-27 | [Density-Based Clustering — DBSCAN ($\epsilon$, `MinPts`, Core/Border/Noise Points)](Day-27/README.md) |
| 28 | 2025-07-28 | [Anomaly Detection — Isolation Forest & Local Outlier Factor (LOF)](Day-28/README.md) |
| 29 | 2025-07-29 | [Web & Text Mining Basics — TF-IDF Document Term Matrices (`sklearn.feature_extraction`)](Day-29/README.md) |
| 30 | 2025-07-30 | [RFM (Recency, Frequency, Monetary) Customer Segmentation Analytics](Day-30/README.md) |
| 31 | 2025-07-31 | [Capstone — Retail Transaction Market Basket & Customer Clustering Pipeline](Day-31/README.md) |

## Backdated commit pipeline

`backdate_commit_pipeline.py` creates a Git history that follows the curriculum dates. Create an **empty** GitHub repository first, then run:

```bash
python backdate_commit_pipeline.py
```

It will:

1. Remove a stale `.git/index.lock`, run `git init` and `git branch -M main` if needed, and make sure `user.name` / `user.email` are set.
2. Ask for the GitHub repository URL, the minimum commits per day (default 2) and the maximum commits per day (default 5).
3. Walk through `2025-07-01` to `2025-07-31`, staging files step by step with sorted daytime timestamps in the `+05:30` timezone.
4. Print a summary table and ask whether to push to `origin main`.

> Use backdated commits only for your own practice repository and be transparent about it if you share the repo.
