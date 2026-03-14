import numpy as np
import pandas as pd
import joblib

model = joblib.load('artifacts/model.joblib')


def preprocess_input(input_dict):
    df = pd.DataFrame([input_dict])

    df.columns = df.columns.str.replace(' ','_').str.lower()

    # loan_to_income
    df['loan_to_income'] = np.where(
        df['income'] != 0,
        (df['loan_amount'] / df['income']).round(2),
        0
    )

    # delinquency_ratio
    df['delinquency_ratio'] = np.where(
        df['total_loan_months'] != 0,
        ((df['delinquent_months'] / df['total_loan_months']) * 100).round(2),
        0
    )

    # avg_dpd_per_deliquency
    df['avg_dpd_per_deliquency'] = np.where(
        df['delinquent_months'] != 0,
        (df['total_dpd'] / df['delinquent_months']).round(2),
        0
    )

    df.drop(
        ['loan_amount','income','delinquent_months','total_dpd'],
        axis=1,
        inplace=True
    )

    return df


def predict(input_dict):
    input_df = preprocess_input(input_dict)

    # Prediction
    prediction = model.predict(input_df)[0]

    # Default Probability
    probability = model.predict_proba(input_df)[0,1]
    probability = round(probability,2)

    # Credit score calculation
    credit_score = int(300 + (1 - probability) * 550)

    # rating bands
    if probability < 0.25:
        risk = "Low Risk"
    elif probability < 0.50:
        risk = "Moderate Risk"
    elif probability < 0.75:
        risk = "High Risk"
    else:
        risk = "Very High Risk"

    return prediction, probability, credit_score, risk