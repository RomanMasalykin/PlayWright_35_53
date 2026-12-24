from playwright.sync_api import Locator, Page



class BasePage:
    path = "/"

    def __init__(self, page: Page):
        self.page =page
        self.login_link = page.get_by_text("LOGIN")
        self.login_link_2 = page.locator("//a[@text()='LOGIN']")

    def open(self):
        self.page.goto(self.path)
        return self