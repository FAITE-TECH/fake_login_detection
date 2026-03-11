# FeaturesFake Login detection

- Predict IP reputation (malicious / normal).

- Uses a pre-trained XGBoost model (xgb_ip_reputation_model.pkl).

- Input features include network traffic metadata (spkts, dpkts, proto, service, etc.).

- Returns classification and probability score.

- Swagger UI available for interactive testing (/docs).


## Installation
1. Clone the repository
```bash
git clone <your-repo-url>
cd fake-login-detection
```

## Setup Instructions
1. Actiavte the virtual environment

2. Install requirements

3. Run server
```bash
uvicorn main:app --reload
```
Access the API: http://127.0.0.1:8000
Access Swagger UI: http://127.0.0.1:8000/docs

## API Endpoints
Predict the fake login requests.
Request Body (JSON):
```bash
 {
  "url_length": 0,
  "has_ip_address": 0,
  "has_https": 0,
  "domain_age_months": 0,
  "has_at_symbol": 0,
  "has_multiple_subdomains": 0,
  "num_input_fields": 0,
  "has_password_field": 0,
  "external_resources_ratio": 0,
  "suspicious_form_action": 0
}
```