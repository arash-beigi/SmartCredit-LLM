import pandas as pd
import xgboost as xgb
import numpy as np

def predict_credit_risk(customer_data):
    model = xgb.XGBClassifier()
    model.load_model("models/credit_risk_xgb.json")

    if isinstance(customer_data, dict):
        df_input = pd.DataFrame([customer_data])
    elif isinstance(customer_data, list):
        df_input = pd.DataFrame([customer_data])
    else:
        df_input = customer_data

    prediction = model.predict(df_input)[0]
    prediction_proba = model.predict_proba(df_input)[0]

    result = {
        "status_code": int(prediction),
        "status_text": "APPROVED" if prediction == 0 else "REJECTED",
        "probability_of_default": float(prediction_proba[1])
    }
    return result

if __name__ == "__main__":

    sample_customer = {
        'person_age': 28,
        'person_income': 60000,
        'person_emp_length': 5.0,
        'loan_grade': 2,            
        'loan_amnt': 10000,
        'loan_int_rate': 11.5,
        'loan_percent_income': 0.16,
        'cb_person_cred_hist_length': 4,
        'person_home_ownership_MORTGAGE': 1,
        'person_home_ownership_OTHER': 0,
        'person_home_ownership_OWN': 0,
        'person_home_ownership_RENT': 0,
        'loan_intent_DEBTCONSOLIDATION': 0,
        'loan_intent_EDUCATION': 1,  
        'loan_intent_HOMEIMPROVEMENT': 0,
        'loan_intent_MEDICAL': 0,
        'loan_intent_PERSONAL': 0,
        'loan_intent_VENTURE': 0,
        'cb_person_default_on_file_N': 1,
        'cb_person_default_on_file_Y': 0
    }

    
    prediction_result = predict_credit_risk(sample_customer)

    print("\n" + "="*50)
    print(" CREDIT RISK EVALUATION REPORT")
    print("="*50)
    print(f"Final Decision:         {prediction_result['status_text']}")
    print(f"Probability of Default: {prediction_result['probability_of_default']:.2%}")
    print("="*50)