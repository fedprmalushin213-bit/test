from pages.base_page import BasePage


class MainPage(BasePage):

    def open_main(self):
        self.open()

    def click_form_authentication(self):
        self.page.click("text=Form Authentication")

    def get_links_count(self):
        return self.page.locator("ul > li > a").count()

    def is_github_banner_visible(self):
        return self.page.locator("text=Fork me on GitHub").is_visible()
