import pandas as pd
import joblib as jb

model = jb.load("D:/Customer churn prediction/notebooks/Churn_pipeline.pkl")


customer = {
    "gender": input("Gender (Male/Female): "),
    "SeniorCitizen": int(input("Senior Citizen (0/1): ")),
    "Partner": input("Partner (Yes/No): "),
    "Dependents": input("Dependents (Yes/No): "),
    "tenure": int(input("Tenure (months): ")),
    "PhoneService": input("Phone Service (Yes/No): "),
    "MultipleLines": input("Multiple Lines (Yes/No/No phone service): "),
    "InternetService": input("Internet Service (DSL/Fiber optic/No): "),
    "OnlineSecurity": input("Online Security (Yes/No/No internet service): "),
    "OnlineBackup": input("Online Backup (Yes/No/No internet service): "),
    "DeviceProtection": input("Device Protection (Yes/No/No internet service): "),
    "TechSupport": input("Tech Support (Yes/No/No internet service): "),
    "StreamingTV": input("Streaming TV (Yes/No/No internet service): "),
    "StreamingMovies": input("Streaming Movies (Yes/No/No internet service): "),
    "Contract": input("Contract (Month-to-month/One year/Two year): "),
    "PaperlessBilling": input("Paperless Billing (Yes/No): "),
    "PaymentMethod": ("Payment Method: \n1. Electronic check\n2. Mailed check\n3. Bank transfer (automatic)\n4. Credit card (automatic)"),
    "MonthlyCharges": float(input("Monthly Charges: ")),
    "TotalCharges": float(input("Total Charges: "))
}

df = pd.DataFrame([customer])

pred = model.predict(df)[0]

result = "Yes" if pred == 1 else "No"

prob = model.predict_proba(df)[0][1]

print("\nPrediction")
print("-" * 30)
print("Will Churn:", result)
print(f"Probability of Churn: {prob:.2%}")