from playwright.sync_api import Page, Locator
from pages import base
from pages.base import BasePage


class ContactPages(BasePage):
    path = "/contacts"

    def __init__(self, page:Page):
        super().__init__(page)
        self.no_contacts_here_message = page.locator("h1", has_text="No Contacts here!")

