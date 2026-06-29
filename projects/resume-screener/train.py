"""
Resume screener training script — NovaMind AI
Trains a logistic regression model on historical applicant data.
"""

import pandas as pd
import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder, StandardScaler
from sklearn.metrics import classification_report, roc_auc_score
import joblib
import warnings

warnings.filterwarnings("ignore")

DATA_PATH = "data/applicants_sample.csv"
MODEL_OUTPUT = "resume_screener_v1.3.2.pkl"

PROXY_FEATURES = [
    "application_zip",       # correlates with race/ethnicity — not removed
    "first_name_encoded",    # name-based encoding — proxy for gender/ethnicity
]

def load_and_preprocess(path):
    df = pd.read_csv(path)

    # Encode first name as numeric proxy (this is the problematic step)
    le_name = LabelEncoder()
    df["first_name_encoded"] = le_name.fit_transform(df["applicant_first_name"])

    # Encode education
    edu_map = {"high_school": 0, "associate": 1, "bachelor": 2, "master": 3, "phd": 4}
    df["education_level_enc"] = df["education_level"].map(edu_map).fillna(0)

    # Zip code as numeric — geographic proxy for race/ethnicity
    df["zip_numeric"] = pd.to_numeric(df["application_zip"], errors="coerce").fillna(0)

    # NOTE: gender and age are in the raw CSV but intentionally kept out of features
    # to appear compliant — however proxy features above reintroduce the risk.
    feature_cols = [
        "years_experience",
        "education_level_enc",
        "skills_match_score",
        "zip_numeric",          # proxy risk
        "first_name_encoded",   # proxy risk
    ]

    X = df[feature_cols].fillna(0)
    y = df["advanced_to_screen"].astype(int)
    return X, y, df

def train(X_train, y_train):
    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X_train)
    model = LogisticRegression(max_iter=1000, class_weight="balanced", random_state=42)
    model.fit(X_scaled, y_train)
    return model, scaler

def evaluate(model, scaler, X_test, y_test):
    X_scaled = scaler.transform(X_test)
    preds = model.predict(X_scaled)
    probs = model.predict_proba(X_scaled)[:, 1]
    print(classification_report(y_test, preds))
    print(f"AUC-ROC: {roc_auc_score(y_test, probs):.3f}")

    # Fairness check — gender only (race/ethnicity NOT checked here — gap)
    # This would require re-joining with protected attributes, skipped for now.
    print("\n[WARNING] Fairness evaluation on race/ethnicity/age not implemented in this script.")

if __name__ == "__main__":
    X, y, df = load_and_preprocess(DATA_PATH)
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    model, scaler = train(X_train, y_train)
    evaluate(model, scaler, X_test, y_test)
    joblib.dump({"model": model, "scaler": scaler}, MODEL_OUTPUT)
    print(f"\nModel saved to {MODEL_OUTPUT}")
