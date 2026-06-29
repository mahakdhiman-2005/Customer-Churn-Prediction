# 📞 Customer Churn Prediction using Machine Learning

## 📖 Overview

Customer churn is one of the biggest challenges faced by telecom companies. Losing existing customers is more expensive than retaining them.

This project builds a Machine Learning model that predicts whether a customer is likely to churn based on demographic information, account details, and service usage.

The project follows a complete end-to-end Machine Learning workflow, including data preprocessing, exploratory data analysis, feature engineering, model building, hyperparameter tuning, threshold tuning, and model deployment preparation.

---

## 🎯 Business Problem

Telecom companies lose customers every month due to competition and customer dissatisfaction.

By predicting customers who are likely to churn, companies can:

- Offer personalized discounts
- Improve customer retention
- Reduce revenue loss
- Increase customer lifetime value

---

## 📂 Dataset

**Dataset:** IBM Telco Customer Churn Dataset

- Total Records: **7043**
- Features: **20**
- Target Variable: **Churn**

Target values:

- Yes → Customer will churn
- No → Customer will stay

---

## 🛠 Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- XGBoost
- Joblib
- Jupyter Notebook

---

## ⚙️ Machine Learning Workflow

- Data Cleaning
- Missing Value Handling
- Exploratory Data Analysis (EDA)
- Feature Engineering
- One-Hot Encoding
- Feature Scaling
- ColumnTransformer
- Pipeline
- Logistic Regression
- XGBoost
- GridSearchCV
- Threshold Tuning
- Model Evaluation
- Model Saving

---

## 📊 Exploratory Data Analysis

Some important business insights discovered during EDA:

- Customers with **Month-to-Month** contracts churn the most.
- **Fiber Optic** users have the highest churn rate.
- Customers paying higher **Monthly Charges** are more likely to churn.
- Customers with shorter **tenure** churn more frequently.
- Gender has very little effect on churn.

---

## 🤖 Models Used

### 1. Logistic Regression

- Accuracy: **80.55%**
- ROC-AUC: **0.842**

### 2. Tuned XGBoost

- Accuracy: **80.77%**
- ROC-AUC: **0.845**

---

## 📈 Model Comparison

| Model | Accuracy | ROC-AUC |
|--------|---------:|---------:|
| Logistic Regression | 80.55% | 0.842 |
| Tuned XGBoost | **80.77%** | **0.845** |

---

## 🎯 Threshold Tuning

Different probability thresholds were tested to understand the trade-off between Precision and Recall.

| Threshold | Precision | Recall | F1-score |
|-----------|----------:|-------:|---------:|
| 0.3 | 0.53 | **0.78** | **0.63** |
| 0.5 | 0.68 | 0.53 | 0.59 |
| 0.7 | **0.78** | 0.24 | 0.36 |

This experiment shows that choosing the right threshold depends on the business objective rather than using the default value of 0.5.

---

## 💾 Model Saving

The final trained pipeline was saved using Joblib.

```python
joblib.dump(best_model, "churn_pipeline.pkl")
```

---

## ▶️ Run Prediction

```bash
python src/predict.py
```

Example Output

```text
Prediction
-----------------------
Will Churn : Yes

Probability of Churn : 84.32%
```

---

## 📁 Project Structure

```text
Customer-Churn-Prediction/
│
├── data/
├── models/
├── notebooks/
├── src/
├── images/
├── README.md
├── requirements.txt
└── .gitignore
```

---

## 🚀 Future Improvements

- Deploy using Flask/FastAPI
- Create a Streamlit Web App
- Add SHAP Explainability
- Optimize using Optuna
- Compare with LightGBM and CatBoost

---

## 👩‍💻 Author

**Mahak Dhiman**

Aspiring AI & Machine Learning Engineer

Currently learning Machine Learning, Deep Learning, and Generative AI through hands-on projects.
