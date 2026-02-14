import pytest
from playwright.sync_api import sync_playwright, Page

@pytest.fixture(scope="session")
def base_url():
    return "https://the-internet.herokuapp.com"

@pytest.fixture
def page(base_url):
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context()
        page = context.new_page()
        page.goto(base_url)
        yield page
        browser.close()


# comment for commit