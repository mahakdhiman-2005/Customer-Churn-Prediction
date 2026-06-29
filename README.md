# Customer Churn Prediction

## 📌 Project Overview

This project predicts whether a telecom customer is likely to churn using Machine Learning.

The project follows a complete ML workflow including data preprocessing, exploratory data analysis (EDA), feature engineering, model training, hyperparameter tuning, threshold tuning, and model evaluation.

---

## 📂 Dataset

IBM Telco Customer Churn Dataset

- Rows: 7043
- Features: 20
- Target: Churn (Yes/No)

---

## 🛠 Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- XGBoost
- Joblib

---

## 🚀 Workflow

- Data Cleaning
- Exploratory Data Analysis
- Feature Engineering
- Pipeline
- ColumnTransformer
- Logistic Regression
- XGBoost
- GridSearchCV
- Threshold Tuning
- Model Saving

---

## 📊 Model Performance

### Logistic Regression

- Accuracy: 80.55%
- ROC-AUC: 0.842

### Tuned XGBoost

- Accuracy: 80.77%
- ROC-AUC: 0.845

---

## 💾 Saved Model

The trained model is stored as:

model/churn_pipeline.pkl

---

## ▶️ Run Prediction

```bash
python src/predict.py
```

---

## 📈 Future Improvements

- Build a Flask/FastAPI web application
- Deploy to Render or Hugging Face Spaces
- Add SHAP explainability