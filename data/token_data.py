from utils.config import AG_EMAIL, AG_PASSWORD

WRONG_PASSWORD = "PasswordSalah123!"
INVALID_TOKEN = "token_tidak_valid"

TOKEN_DATA = {
    "valid": {"email": AG_EMAIL, "password": AG_PASSWORD},
    "wrong_password": {"email": AG_EMAIL, "password": WRONG_PASSWORD},
    "unregistered_email": {"email": "unregistered_final_project@mailinator.com", "password": WRONG_PASSWORD}
}
