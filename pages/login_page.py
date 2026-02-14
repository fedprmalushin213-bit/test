from pages.base_page import BasePage


class LoginPage(BasePage):

    def open_login(self):
        self.open("/login")

    def login(self, username, password):
        self.page.fill("#username", username) # либо input[id='username']
        self.page.fill("#password", password) # либо input[id='password']
        self.page.click("button[type='submit']")

    def get_flash_message(self):
        return self.page.locator("#flash").inner_text()
