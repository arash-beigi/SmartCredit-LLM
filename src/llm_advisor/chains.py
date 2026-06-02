import os
from groq import Groq
from src.ml_engine.predict import predict_credit_risk 
from src.llm_advisor.prompts import SYSTEM_PROMPT, format_report_prompt
from dotenv import load_dotenv
load_dotenv()

def generate_advisor_report(customer_data) :

    ml_result = predict_credit_risk(customer_data)
    user_prompt = format_report_prompt(customer_data,ml_result)
    client = Groq(api_key=os.environ.get("GROQ_API_KEY"))

    print(" Sending data to Groq...")

    chat_completion = client.chat.completions.create(
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": user_prompt}
        ],
        model="llama-3.1-8b-instant",
        temperature=0.2,
    )

    llm_report = chat_completion.choices[0].message.content
    return llm_report

if __name__ == "__main__":

    sample_customer = {
        'person_age': 28, 'person_income': 60000, 'person_emp_length': 5.0,
        'loan_grade': 2, 'loan_amnt': 10000, 'loan_int_rate': 11.5,
        'loan_percent_income': 0.16, 'cb_person_cred_hist_length': 4,
        'person_home_ownership_MORTGAGE': 1, 'person_home_ownership_OTHER': 0,
        'person_home_ownership_OWN': 0, 'person_home_ownership_RENT': 0,
        'loan_intent_DEBTCONSOLIDATION': 0, 'loan_intent_EDUCATION': 1,  
        'loan_intent_HOMEIMPROVEMENT': 0, 'loan_intent_MEDICAL': 0,
        'loan_intent_PERSONAL': 0, 'loan_intent_VENTURE': 0,
        'cb_person_default_on_file_N': 1, 'cb_person_default_on_file_Y': 0
    }

    report = generate_advisor_report(sample_customer)
    print("\n" + "="*60)
    print(" GENERATED LLM CREDIT RISK ADVISORY REPORT:")
    print("="*60)
    print(report)
    print("="*60)


   
