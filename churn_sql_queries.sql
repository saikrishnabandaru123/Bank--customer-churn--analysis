-- ============================================
-- Bank Customer Churn Analysis - SQL Queries
-- ============================================

-- 1. Overall churn rate
SELECT 
    COUNT(*) AS total_customers,
    SUM(Exited) AS churned,
    ROUND(100.0 * SUM(Exited) / COUNT(*), 2) AS churn_rate_pct
FROM bank_churn;

-- 2. Churn rate by Geography
SELECT 
    Geography,
    COUNT(*) AS total,
    SUM(Exited) AS churned,
    ROUND(100.0 * SUM(Exited) / COUNT(*), 2) AS churn_rate_pct
FROM bank_churn
GROUP BY Geography
ORDER BY churn_rate_pct DESC;

-- 3. Churn rate by Gender
SELECT 
    Gender,
    COUNT(*) AS total,
    SUM(Exited) AS churned,
    ROUND(100.0 * SUM(Exited) / COUNT(*), 2) AS churn_rate_pct
FROM bank_churn
GROUP BY Gender;

-- 4. Churn rate by Age Group
SELECT 
    CASE 
        WHEN Age < 30 THEN 'Under 30'
        WHEN Age BETWEEN 30 AND 45 THEN '30-45'
        WHEN Age BETWEEN 46 AND 60 THEN '46-60'
        ELSE 'Above 60'
    END AS age_group,
    COUNT(*) AS total,
    SUM(Exited) AS churned,
    ROUND(100.0 * SUM(Exited) / COUNT(*), 2) AS churn_rate_pct
FROM bank_churn
GROUP BY age_group
ORDER BY churn_rate_pct DESC;

-- 5. Churn by Number of Products
SELECT 
    NumOfProducts,
    COUNT(*) AS total,
    SUM(Exited) AS churned,
    ROUND(100.0 * SUM(Exited) / COUNT(*), 2) AS churn_rate_pct
FROM bank_churn
GROUP BY NumOfProducts
ORDER BY NumOfProducts;

-- 6. Churn by Active Member status
SELECT 
    IsActiveMember,
    COUNT(*) AS total,
    SUM(Exited) AS churned,
    ROUND(100.0 * SUM(Exited) / COUNT(*), 2) AS churn_rate_pct
FROM bank_churn
GROUP BY IsActiveMember;

-- 7. High-risk customers: Inactive, low credit, high balance
SELECT 
    CustomerId,
    Surname,
    Age,
    Geography,
    CreditScore,
    Balance,
    NumOfProducts,
    IsActiveMember
FROM bank_churn
WHERE 
    Exited = 0                    -- still active customers
    AND IsActiveMember = 0        -- but inactive
    AND CreditScore < 600         -- low credit score
    AND Balance > 50000           -- high balance at risk
ORDER BY Balance DESC
LIMIT 20;

-- 8. Average balance and credit score: churned vs retained
SELECT 
    Exited,
    ROUND(AVG(CreditScore), 2) AS avg_credit_score,
    ROUND(AVG(Balance), 2) AS avg_balance,
    ROUND(AVG(Tenure), 2) AS avg_tenure,
    ROUND(AVG(Age), 2) AS avg_age
FROM bank_churn
GROUP BY Exited;
