from pages.base_page import BasePage


class SecurePage(BasePage):

    def is_logout_visible(self):
        return self.page.locator("a[href='/logout']").is_visible()

    def get_heading(self):
        return self.page.locator("h2").inner_text().strip()

    def get_subheading(self):
        return self.page.locator("h4.subheader").inner_text().strip()

    def logout(self):
        self.page.click("a[href='/logout']")