from pydantic import BaseModel, Field

class CustomerDataInput(BaseModel):
    person_age: int = Field(..., description="Age of the customer", example=28)
    person_income: int = Field(..., description="Annual income", example=60000)
    person_emp_length: float = Field(..., description="Employment length in years", example=5.0)
    loan_grade: int = Field(..., description="Loan grade encoded as integer", example=2)
    loan_amnt: int = Field(..., description="Requested loan amount", example=10000)
    loan_int_rate: float = Field(..., description="Loan interest rate", example=11.5)
    loan_percent_income: float = Field(..., description="Debt-to-income ratio", example=0.16)
    cb_person_cred_hist_length: int = Field(..., description="Credit history length", example=4)
    person_home_ownership_MORTGAGE: int = Field(..., example=1)
    person_home_ownership_OTHER: int = Field(..., example=0)
    person_home_ownership_OWN: int = Field(..., example=0)
    person_home_ownership_RENT: int = Field(..., example=0)
    loan_intent_DEBTCONSOLIDATION: int = Field(..., example=0)
    loan_intent_EDUCATION: int = Field(..., example=1)
    loan_intent_HOMEIMPROVEMENT: int = Field(..., example=0)
    loan_intent_MEDICAL: int = Field(..., example=0)
    loan_intent_PERSONAL: int = Field(..., example=0)
    loan_intent_VENTURE: int = Field(..., example=0)
    cb_person_default_on_file_N: int = Field(..., example=1)
    cb_person_default_on_file_Y: int = Field(..., example=0)
    