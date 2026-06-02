# SmartCredit-LLM: AI-Powered Credit Risk Assessment System

SmartCredit-LLM is an enterprise-grade, hybrid financial technology solution that bridges statistical machine learning with generative AI. The system predicts the **Probability of Default (PD)** using a highly optimized **XGBoost** model and automatically delivers a comprehensive, production-ready Credit Risk Advisory Report utilizing the **Llama 3.1 (8B)** model via **Groq Cloud API**. The entire pipeline is exposed through a high-performance **FastAPI** web service.

---

## 🏛️ System Architecture

The project follows a decoupled, modular design pattern to ensure clean separation of concerns:

1. **ML Engine (`src/ml_engine`)**: Handles data preprocessing, feature scaling, and high-fidelity risk scoring using XGBoost.
2. **LLM Advisor (`src/llm_advisor`)**: Orchestrates prompt formatting, context mapping from one-hot encoded variables to readable financial prose, and low-latency response generation.
3. **API Layer (`src/api`)**: Manages request validation through Pydantic schemas and exposes endpoints via FastAPI and Uvicorn.

---

## ⚡ Tech Stack & Tooling

* **Backend Framework:** FastAPI (Asynchronous Python Web Framework)
* **Server Gateway:** Uvicorn (ASGI Server)
* **Machine Learning Engine:** XGBoost, Scikit-Learn, Joblib
* **Generative AI Orchestration:** Groq Cloud SDK (Llama 3.1 8B Instant)
* **Data Validation:** Pydantic v2
* **Environment Management:** Python-dotenv

---

## 📂 Project Structure

```text
SmartCredit-LLM/
├── src/
│   ├── __init__.py
│   ├── ml_engine/
│   │   ├── __init__.py
│   │   ├── model/                  # Saved XGBoost weights and scalers
│   │   └── predict.py              # Statistical inference pipeline
│   ├── llm_advisor/
│   │   ├── __init__.py
│   │   ├── prompts.py              # Structured templates & system instructions
│   │   └── chains.py               # LLM integration & orchestration logic
│   └── api/
│       ├── __init__.py
│       ├── schemas.py              # Pydantic input validation models
│       └── main.py                 # FastAPI application and endpoints
├── .env                            # Local environment variables (API keys)
├── .gitignore                      # Safe deployment exclusions
├── requirements.txt                # Fixed dependency tree
└── README.md                       # Documentation