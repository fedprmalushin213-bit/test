from pages.login_page import LoginPage
from pages.secure_page import SecurePage
from config.settings import CREDENTIALS_USERNAME, CREDENTIALS_PASSWORD

def test_login_logout_flow(page, base_url):
    login = LoginPage(page, base_url)
    login.open_login()
    assert "/login" in page.url

    login.login(CREDENTIALS_USERNAME, CREDENTIALS_PASSWORD)
    page.wait_for_url("**/secure", timeout=5000)

    assert "/secure" in page.url

    secure = SecurePage(page, base_url)
    assert secure.get_heading() == "Secure Area"
    assert secure.get_subheading() == "Welcome to the Secure Area. When you are done click logout below."

    assert secure.is_logout_visible()
    secure.logout()

    page.wait_for_url("**/login", timeout=5000)
    assert "/login" in page.url