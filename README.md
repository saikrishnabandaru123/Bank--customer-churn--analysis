# 🏦 Bank Customer Churn Analysis

> **End-to-end data analysis project** — SQL exploration → Python ML pipeline → Power BI dashboard → Business insights

![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=flat&logo=python&logoColor=white)
![SQL](https://img.shields.io/badge/SQL-DB2%2FMySQL-orange?style=flat&logo=postgresql&logoColor=white)
![Power BI](https://img.shields.io/badge/Power%20BI-Dashboard-F2C811?style=flat&logo=powerbi&logoColor=black)
![scikit-learn](https://img.shields.io/badge/scikit--learn-ML-F7931E?style=flat&logo=scikit-learn&logoColor=white)

---

## 📌 Project Summary

Analyzed 10,000 bank customer records to identify churn drivers and build a predictive model.  
Delivered a Power BI dashboard and actionable retention recommendations for stakeholders.

| Metric | Result |
|---|---|
| Dataset size | 10,000 customers |
| Model accuracy | ~89% (Random Forest) |
| ROC-AUC | 0.86 |
| Top churn driver | Age (46–60) |
| Highest-risk geography | Germany (32.4% churn) |

---

## 🗂️ Repository Structure

```
bank-churn-analysis/
│
├── data/
│   └── Churn_Modelling.csv          # Raw dataset (from Kaggle)
│
├── sql/
│   └── churn_sql_queries.sql        # Exploratory SQL queries (8 analyses)
│
├── notebooks/
│   └── churn_analysis.py            # Full Python pipeline (EDA + ML)
│
├── outputs/
│   ├── eda_plots.png                # EDA visualizations
│   ├── confusion_matrices.png       # Model evaluation
│   ├── feature_importance.png       # Top churn drivers
│   └── segment_risk_table.csv       # Power BI data source
│
├── dashboard/
│   └── Powerbi_dashboard_mockup     # Power BI dashboard file
│
└── README.md
```

---

## 🔍 Problem Statement

Customer churn is one of the biggest revenue leakage problems in banking.  
Retaining an existing customer costs **5× less** than acquiring a new one.

**Business question:**  
*"Which customers are most likely to leave, and what can the bank do about it?"*

---

## 📊 Approach

### 1. SQL Exploration
Ran 8 analytical queries to understand churn patterns:
- Churn rate overall, by geography, gender, age group
- Churn by number of products and active membership status
- Identified high-risk customers (inactive, low credit score, high balance)
- Compared average balance, credit score, tenure across churned vs retained

### 2. Python EDA & ML Pipeline
```
pandas → data cleaning & encoding
matplotlib / seaborn → 6 EDA visualizations
scikit-learn → Logistic Regression + Random Forest
```

**Steps:**
1. Load & clean data (drop identifiers, encode categoricals)
2. Exploratory analysis — distributions, correlations, segment churn rates
3. Train/test split (80/20, stratified)
4. Logistic Regression baseline
5. Random Forest (200 estimators) — best model
6. Evaluate: Accuracy, F1-score, ROC-AUC, Confusion Matrix
7. Feature importance extraction
8. Segment risk table export for dashboard

### 3. Power BI Dashboard (3 pages)
| Page | Visuals |
|---|---|
| Overview | 4 KPI cards, filled map by geography, churn trend line |
| Segment Analysis | Age group bar chart, gender donut, product-level churn |
| Risk & Insights | High-risk segment table, top feature importance, recommendations |

---

## 📈 Key Findings

1. **Germany churns 2× more** than France and Spain (32.4% vs ~16%)
2. **Age 46–60 is the highest-risk group** with a 56% churn rate
3. **Inactive members** are 3× more likely to churn than active ones
4. **Customers with 3–4 products** have dramatically higher churn — possible product-fit issue
5. **Women churn more than men** (25.1% vs 16.5%) — gap requires further investigation

---

## 💡 Business Recommendations

| Priority | Action |
|---|---|
| 🔴 High | Launch Germany-specific retention campaign targeting 46–60 age group |
| 🟡 Medium | Re-engagement email series for inactive members (login nudges, personalized offers) |
| 🟡 Medium | Review multi-product bundle UX — high churn for 3+ product customers may signal complexity |
| 🟢 Low | Introduce loyalty tiers for long-tenure customers to reward and retain them |

> Estimated impact: Reducing churn from 20.4% → 17% could retain ~340 customers/quarter, protecting **~$31M in deposits** at average balance of $91K.

---

## 🚀 How to Run

### Prerequisites
```bash
pip install pandas scikit-learn matplotlib seaborn
```

### Dataset
Download from Kaggle:  
[Bank Customer Churn Prediction](https://www.kaggle.com/datasets/shantanudhakadd/bank-customer-churn-prediction)  
Rename to `Churn_Modelling.csv` and place in `/data`

### Run the pipeline
```bash
python notebooks/churn_analysis.py
```

Outputs saved to `/outputs/`:
- `eda_plots.png`
- `confusion_matrices.png`
- `feature_importance.png`
- `segment_risk_table.csv`

### Power BI
1. Open `dashboard/ChurnDashboard.pbix`
2. Connect data source to `outputs/segment_risk_table.csv`
3. Refresh visuals

---

## 🛠️ Tech Stack

| Tool | Purpose |
|---|---|
| Python (pandas) | Data cleaning, EDA, feature engineering |
| scikit-learn | Logistic Regression, Random Forest, evaluation |
| matplotlib / seaborn | Visualizations |
| SQL | Exploratory queries, segmentation |
| Power BI | Interactive business dashboard |

