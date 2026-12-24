import pytest
from playwright.sync_api import Page

from pages.auth import AuthPage


@pytest.fixture
def auth_page(page: Page):
    return AuthPage(page).open()