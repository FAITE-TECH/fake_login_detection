from pydantic import BaseModel

class LoginPageFeatures(BaseModel):
    url_length: int
    has_ip_address: int
    has_https: int
    domain_age_months: int
    has_at_symbol: int
    has_multiple_subdomains: int
    num_input_fields: int
    has_password_field: int
    external_resources_ratio: float
    suspicious_form_action: int
