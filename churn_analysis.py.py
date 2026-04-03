# ============================================
# Bank Customer Churn Analysis - Python Pipeline
# ============================================
# Dataset: https://www.kaggle.com/datasets/shantanudhakadd/bank-customer-churn-prediction
# Install: pip install pandas scikit-learn matplotlib seaborn

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder, StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    classification_report, confusion_matrix,
    roc_auc_score, ConfusionMatrixDisplay
)

# ── 1. LOAD DATA ──────────────────────────────────────────────
df = pd.read_csv("Churn_Modelling.csv")
print("Shape:", df.shape)
print(df.head())

# ── 2. CLEAN & PREPROCESS ─────────────────────────────────────
# Drop irrelevant columns
df.drop(columns=["RowNumber", "CustomerId", "Surname"], inplace=True)

# Encode categoricals
le = LabelEncoder()
df["Gender"] = le.fit_transform(df["Gender"])          # Male=1, Female=0
df = pd.get_dummies(df, columns=["Geography"], drop_first=False)

print("\nMissing values:\n", df.isnull().sum())
print("\nChurn distribution:\n", df["Exited"].value_counts(normalize=True).round(3))

# ── 3. EDA PLOTS ──────────────────────────────────────────────
fig, axes = plt.subplots(2, 3, figsize=(16, 10))
fig.suptitle("Churn EDA - Key Distributions", fontsize=16, fontweight="bold")

# Churn rate overall
df["Exited"].value_counts().plot.pie(
    labels=["Retained", "Churned"], autopct="%1.1f%%",
    colors=["#4CAF50", "#F44336"], ax=axes[0, 0]
)
axes[0, 0].set_title("Overall Churn Rate")
axes[0, 0].set_ylabel("")

# Age distribution by churn
df.groupby("Exited")["Age"].plot.hist(
    alpha=0.6, bins=30, ax=axes[0, 1], legend=True
)
axes[0, 1].set_title("Age Distribution by Churn")
axes[0, 1].legend(["Retained", "Churned"])

# Balance distribution
df.groupby("Exited")["Balance"].plot.hist(
    alpha=0.6, bins=30, ax=axes[0, 2], legend=True
)
axes[0, 2].set_title("Balance Distribution by Churn")

# Churn by NumOfProducts
churn_by_product = df.groupby("NumOfProducts")["Exited"].mean() * 100
churn_by_product.plot.bar(color="#2196F3", ax=axes[1, 0])
axes[1, 0].set_title("Churn Rate by # of Products")
axes[1, 0].set_ylabel("Churn Rate (%)")
axes[1, 0].tick_params(axis="x", rotation=0)

# Credit Score distribution
df.groupby("Exited")["CreditScore"].plot.hist(
    alpha=0.6, bins=30, ax=axes[1, 1], legend=True
)
axes[1, 1].set_title("Credit Score by Churn")

# Correlation heatmap
numeric_cols = ["CreditScore", "Age", "Tenure", "Balance",
                "NumOfProducts", "HasCrCard", "IsActiveMember",
                "EstimatedSalary", "Exited"]
sns.heatmap(
    df[numeric_cols].corr(), annot=True, fmt=".2f",
    cmap="coolwarm", ax=axes[1, 2], linewidths=0.5
)
axes[1, 2].set_title("Correlation Heatmap")

plt.tight_layout()
plt.savefig("eda_plots.png", dpi=150, bbox_inches="tight")
plt.show()
print("EDA saved → eda_plots.png")

# ── 4. FEATURE / TARGET SPLIT ────────────────────────────────
X = df.drop(columns=["Exited"])
y = df["Exited"]

scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

X_train, X_test, y_train, y_test = train_test_split(
    X_scaled, y, test_size=0.2, random_state=42, stratify=y
)

# ── 5. LOGISTIC REGRESSION ────────────────────────────────────
lr = LogisticRegression(max_iter=1000, random_state=42)
lr.fit(X_train, y_train)
y_pred_lr = lr.predict(X_test)

print("\n── Logistic Regression ──")
print(classification_report(y_test, y_pred_lr))
print(f"ROC-AUC: {roc_auc_score(y_test, lr.predict_proba(X_test)[:,1]):.4f}")

# ── 6. RANDOM FOREST ─────────────────────────────────────────
rf = RandomForestClassifier(n_estimators=200, random_state=42, n_jobs=-1)
rf.fit(X_train, y_train)
y_pred_rf = rf.predict(X_test)

print("\n── Random Forest ──")
print(classification_report(y_test, y_pred_rf))
print(f"ROC-AUC: {roc_auc_score(y_test, rf.predict_proba(X_test)[:,1]):.4f}")

# ── 7. CONFUSION MATRIX PLOT ─────────────────────────────────
fig, axes = plt.subplots(1, 2, figsize=(12, 5))
for ax, model, preds, title in zip(
    axes,
    [lr, rf],
    [y_pred_lr, y_pred_rf],
    ["Logistic Regression", "Random Forest"]
):
    ConfusionMatrixDisplay(
        confusion_matrix(y_test, preds),
        display_labels=["Retained", "Churned"]
    ).plot(ax=ax, colorbar=False, cmap="Blues")
    ax.set_title(title)

plt.tight_layout()
plt.savefig("confusion_matrices.png", dpi=150, bbox_inches="tight")
plt.show()

# ── 8. FEATURE IMPORTANCE ────────────────────────────────────
feature_names = df.drop(columns=["Exited"]).columns
importances = pd.Series(rf.feature_importances_, index=feature_names)
importances.sort_values(ascending=True).tail(10).plot.barh(
    figsize=(8, 5), color="#FF5722"
)
plt.title("Top 10 Feature Importances (Random Forest)", fontweight="bold")
plt.xlabel("Importance Score")
plt.tight_layout()
plt.savefig("feature_importance.png", dpi=150, bbox_inches="tight")
plt.show()

print("\nTop 5 churn drivers:")
print(importances.sort_values(ascending=False).head(5))

# ── 9. SEGMENT RISK TABLE ────────────────────────────────────
# Load original for readable segment analysis
df_orig = pd.read_csv("Churn_Modelling.csv")
df_orig.drop(columns=["RowNumber", "CustomerId", "Surname"], inplace=True)

segment = df_orig.groupby(["Geography", "Gender"]).agg(
    total=("Exited", "count"),
    churned=("Exited", "sum"),
    avg_balance=("Balance", "mean"),
    avg_credit=("CreditScore", "mean")
).assign(churn_rate=lambda x: (x.churned / x.total * 100).round(2))

print("\nChurn Risk by Segment:")
print(segment.sort_values("churn_rate", ascending=False))
segment.to_csv("segment_risk_table.csv")
print("Segment table saved → segment_risk_table.csv")
