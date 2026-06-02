from fastapi import FastAPI
from src.api.schemas import CustomerDataInput
from src.llm_advisor.chains import generate_advisor_report

app = FastAPI(
    title="CrediBot: AI-Powered Credit Risk API",
    description="An API that predicts credit risk using XGBoost and generates expert reports using Groq LLM.",
    version="1.0"
)

@app.get("/")
def read_root():
    return {"status": "healthy", "message": "CrediBot API is up and running!"}

@app.post("/predict")
def predict_and_report(customer_input: CustomerDataInput):

    raw_customer_dict = customer_input.model_dump()
    final_report = generate_advisor_report(raw_customer_dict)

    return {
        "status": "success",
        "credit_risk_report": final_report
    }