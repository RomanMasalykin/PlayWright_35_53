from playwright.sync_api import Page, expect
from pages.base import BasePage
from models import User


class AuthPage(BasePage):

    path = "/login"

    def __init__(self, page: Page):
        super().__init__(page)
        self.login_button = page.get_by_role("button", name="login")
        self.email = page.locator("input[placeholder='Email']")
        self.password = page.locator("input[placeholder='Password']")

    def login(self, user: User) -> None:
        self.fill_from(user)
        self.login_button.click()


    def fill_from(self, user: User) -> None:
        self.email.fill(user.email)
        self.password.fill(user.password)



