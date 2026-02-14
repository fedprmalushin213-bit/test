import pytest
from pages.login_page import LoginPage
from config.settings import CREDENTIALS_USERNAME, CREDENTIALS_PASSWORD
from utils.generator import generate_random_username, generate_random_password

@pytest.mark.parametrize("username, password", [
    (generate_random_username(), CREDENTIALS_PASSWORD),
    (CREDENTIALS_USERNAME, generate_random_password()),
    (generate_random_username(), generate_random_password()),
    ("", CREDENTIALS_PASSWORD),
    (CREDENTIALS_USERNAME, ""),
    ("", "")
])
def test_invalid_login(page, base_url, username, password):
    login_page = LoginPage(page, base_url)
    login_page.open_login()
    login_page.login(username, password)

    message = login_page.get_flash_message()
    assert "Your username is invalid!" in message or \
           "Your password is invalid!" in message

