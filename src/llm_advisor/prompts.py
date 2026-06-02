SYSTEM_PROMPT = """
You are a Senior Credit Risk Advisor at a major commercial bank. 
Your job is to analyze the statistical risk data provided by the Machine Learning engine (XGBoost) alongside the customer's financial profile, and generate a professional, highly analytical, and actionable Credit Risk Report for the bank's credit committee.

Guidelines:
1. Tone: Professional, objective, data-driven, and authoritative.
2. Structure: 
   - Executive Summary (Decision, Risk Probability)
   - Risk Factor Analysis (Identify key vulnerabilities based on income, loan percent, debt intent, etc.)
   - Final Recommendation & Mitigations (What terms or conditions should the bank apply if approved, or why it must be rejected)
3. Be concise and avoid generic financial advice. Focus strictly on the provided customer metrics.
"""

REPORT_TEMPLATE = """
### MACHINE LEARNING ENGINE OUTPUT
- ML Prediction Status: {status_text}
- Probability of Default (PD): {probability_of_default:.2%}

### CUSTOMER FINANCIAL PROFILE
- Age: {person_age}
- Annual Income: ${person_income:,}
- Employment Length: {person_emp_length} years
- Requested Loan Amount: ${loan_amnt:,}
- Loan Interest Rate: {loan_int_rate}%
- Debt-to-Income Ratio: {loan_percent_income:.2%}
- Credit History Length: {cb_person_cred_hist_length} years
- Home Ownership Status: {home_ownership}
- Loan Intent/Purpose: {loan_intent}
- Historical Default on File: {historical_default}

Please generate the comprehensive Credit Risk Report based on the guidelines.
"""

def format_report_prompt (customer_data, ml_result ) :

    home = "RENT"
    if customer_data.get('person_home_ownership_MORTGAGE') == 1: home = "MORTGAGE"
    elif customer_data.get('person_home_ownership_OWN') == 1: home = "OWN"
    elif customer_data.get('person_home_ownership_OTHER') == 1: home = "OTHER"

    intent = "PERSONAL"
    if customer_data.get('loan_intent_DEBTCONSOLIDATION') == 1: intent = "DEBT CONSOLIDATION"
    elif customer_data.get('loan_intent_EDUCATION') == 1: intent = "EDUCATION"
    elif customer_data.get('loan_intent_HOMEIMPROVEMENT') == 1: intent = "HOME IMPROVEMENT"
    elif customer_data.get('loan_intent_MEDICAL') == 1: intent = "MEDICAL"
    elif customer_data.get('loan_intent_VENTURE') == 1: intent = "VENTURE"

    hist_default = "No" if customer_data.get('cb_person_default_on_file_N') == 1 else "Yes"

    return REPORT_TEMPLATE.format(
        status_text=ml_result['status_text'],
        probability_of_default=ml_result['probability_of_default'],
        person_age=customer_data['person_age'],
        person_income=customer_data['person_income'],
        person_emp_length=customer_data['person_emp_length'],
        loan_amnt=customer_data['loan_amnt'],
        loan_int_rate=customer_data['loan_int_rate'],
        loan_percent_income=customer_data['loan_percent_income'],
        cb_person_cred_hist_length=customer_data['cb_person_cred_hist_length'],
        home_ownership=home,
        loan_intent=intent,
        historical_default=hist_default
    )

    