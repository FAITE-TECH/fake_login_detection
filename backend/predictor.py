import joblib
import numpy as np

model = joblib.load("../models/model.pkl")

def predict_login_page(features: dict):
    data = np.array([[
        features["url_length"],
        features["has_ip_address"],
        features["has_https"],
        features["domain_age_months"],
        features["has_at_symbol"],
        features["has_multiple_subdomains"],
        features["num_input_fields"],
        features["has_password_field"],
        features["external_resources_ratio"],
        features["suspicious_form_action"]
    ]])

    prediction = model.predict(data)[0]
    probability = model.predict_proba(data)[0][1]

    return prediction, probability
