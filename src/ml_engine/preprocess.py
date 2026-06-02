import os
import pandas as pd
from sklearn.model_selection import train_test_split

def run_preproseccing():
    raw_data_path = "data/raw/credit_risk_dataset.csv"
    output_dir = "data/processed"

    os.makedirs(output_dir, exist_ok=True)

    if not os.path.exists(raw_data_path):
        print("There is NO data")
        return
    df = pd.read_csv(raw_data_path)

    loan_median = df['loan_int_rate'].median()
    df['loan_int_rate'] = df['loan_int_rate'].fillna(loan_median)
    df['person_emp_length'] = df['person_emp_length'].fillna(0)

    df = df[df['person_age'] < 100]
    df = df[df['person_emp_length'] < 60]
    df = df[df['loan_percent_income'] <= 0.85]

    Q1 = df['person_income'].quantile(0.25)
    Q3 = df['person_income'].quantile(0.75)
    IQR = Q3 - Q1
    upper_bound = Q3 + 1.5 * IQR
    df = df[df['person_income'] <= upper_bound]

    grade_mapping = {'A': 1, 'B': 2, 'C': 3, 'D': 4, 'E': 5, 'F': 6, 'G': 7}
    df['loan_grade'] = df['loan_grade'].map(grade_mapping)

    df_encoded = pd.get_dummies(df, columns=['person_home_ownership', 'loan_intent', 'cb_person_default_on_file'])
    
    bool_cols = df_encoded.select_dtypes(include='bool').columns
    df_encoded = df_encoded.astype({col: 'int' for col in bool_cols})

    X = df_encoded.drop(columns=['loan_status'])
    y = df_encoded['loan_status']

    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    X_train.to_csv(f"{output_dir}/X_train.csv", index=False)
    X_test.to_csv(f"{output_dir}/X_test.csv", index=False)
    y_train.to_csv(f"{output_dir}/y_train.csv", index=False)
    y_test.to_csv(f"{output_dir}/y_test.csv", index=False)

    print ("DONE")

if __name__ == "__main__":
    run_preproseccing()
