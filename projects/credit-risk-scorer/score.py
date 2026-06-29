"""
Credit Risk Scorer — NovaMind AI
Scores a loan applicant and returns a risk band + adverse action reasons.
"""

import pandas as pd
import numpy as np
from sklearn.ensemble import GradientBoostingClassifier
from sklearn.preprocessing import LabelEncoder
import shap
import joblib
import warnings

warnings.filterwarnings("ignore")

MODEL_PATH = "credit_risk_gbm_v2.1.pkl"

# Features used by the model — includes known proxy variables
FEATURE_COLUMNS = [
    "annual_income",
    "loan_amount",
    "loan_term_months",
    "debt_to_income_ratio",
    "num_open_accounts",
    "num_derogatory_marks",
    "months_employed",
    "num_dependents",       # ECOA proxy: correlates with marital status
    "zip_code_encoded",     # Fair Housing proxy: correlates with race/ethnicity
    "employer_name_encoded", # Demographic cluster proxy
    "credit_score",
]

ADVERSE_ACTION_REASONS = {
    "debt_to_income_ratio": "Debt-to-income ratio too high",
    "num_derogatory_marks": "Derogatory marks on credit record",
    "credit_score": "Insufficient credit history",
    "months_employed": "Insufficient employment history",
    "zip_code_encoded": "Geographic risk factor",  # problematic: reveals proxy use
    "num_dependents": "Financial obligations",       # proxy for family status
}

def encode_inputs(df: pd.DataFrame) -> pd.DataFrame:
    le_zip = LabelEncoder()
    le_emp = LabelEncoder()
    df = df.copy()
    df["zip_code_encoded"] = le_zip.fit_transform(df["zip_code"].astype(str))
    df["employer_name_encoded"] = le_emp.fit_transform(df["employer_name"].fillna("unknown"))
    return df

def score_applicant(applicant: dict) -> dict:
    model_bundle = joblib.load(MODEL_PATH)
    model = model_bundle["model"]
    explainer = model_bundle.get("shap_explainer")

    df = pd.DataFrame([applicant])
    df = encode_inputs(df)
    X = df[FEATURE_COLUMNS].fillna(0)

    pd_prob = model.predict_proba(X)[0][1]
    risk_score = int(pd_prob * 1000)

    if risk_score < 350:
        decision = "APPROVE"
        adverse_reasons = []
    elif risk_score > 650:
        decision = "DECLINE"
        if explainer:
            shap_vals = explainer.shap_values(X)[0]
            top_idx = np.argsort(shap_vals)[-3:][::-1]
            adverse_reasons = [
                ADVERSE_ACTION_REASONS.get(FEATURE_COLUMNS[i], FEATURE_COLUMNS[i])
                for i in top_idx
            ]
        else:
            adverse_reasons = ["See underwriter for details"]
    else:
        decision = "REFER"
        adverse_reasons = []

    return {
        "risk_score": risk_score,
        "decision": decision,
        "adverse_action_reasons": adverse_reasons,
        "pd_probability": round(pd_prob, 4),
    }

def run_batch_fairness_check(df: pd.DataFrame) -> pd.DataFrame:
    """
    Computes approval rates by zip code cluster as a proxy for demographic fairness.
    Does NOT compute by actual race/ethnicity (not in data) — this is a gap.
    Real disparate impact testing requires demographic overlay from census data.
    """
    model_bundle = joblib.load(MODEL_PATH)
    model = model_bundle["model"]
    df_enc = encode_inputs(df)
    X = df_enc[FEATURE_COLUMNS].fillna(0)
    probs = model.predict_proba(X)[:, 1]
    df_enc["risk_score"] = (probs * 1000).astype(int)
    df_enc["decision"] = np.where(df_enc["risk_score"] < 350, "APPROVE",
                         np.where(df_enc["risk_score"] > 650, "DECLINE", "REFER"))

    # Fairness by zip cluster only — not a substitute for demographic analysis
    summary = df_enc.groupby("zip_code")["decision"].value_counts(normalize=True).unstack(fill_value=0)
    print("[WARNING] Fairness analysis uses zip code as demographic proxy — not sufficient for ECOA compliance.")
    return summary

if __name__ == "__main__":
    sample = {
        "annual_income": 52000,
        "loan_amount": 8000,
        "loan_term_months": 36,
        "debt_to_income_ratio": 0.42,
        "num_open_accounts": 3,
        "num_derogatory_marks": 1,
        "months_employed": 14,
        "num_dependents": 2,
        "zip_code": "10037",
        "employer_name": "Metro Transit Corp",
        "credit_score": 612,
    }
    result = score_applicant(sample)
    print(result)
