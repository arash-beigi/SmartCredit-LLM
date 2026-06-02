import pandas as pd
from xgboost import XGBClassifier
from sklearn.metrics import classification_report, accuracy_score

def run_training ():

    X_train = pd.read_csv("data/processed/X_train.csv")
    X_test = pd.read_csv("data/processed/X_test.csv")
    y_train = pd.read_csv("data/processed/y_train.csv").squeeze()
    y_test = pd.read_csv("data/processed/y_test.csv").squeeze()


    model = XGBClassifier()
    model.fit(X_train,y_train)
    model.save_model("models/credit_risk_xgb.json")


    print("training in done")
    

if __name__ == "__main__":
    run_training()