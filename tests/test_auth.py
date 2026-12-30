

import pytest
from playwright.sync_api import Page, expect
from dataclasses import replace

import re

from pages.auth import AuthPage
from pages.contacts import ContactPages
from pages.data import exists_user, new_user


def test_login_link(page:Page):
    page.goto("/home")
    auth_page = AuthPage(page)
    auth_page.login_link.click()
    expect(auth_page.login_button).to_be_visible()



def test_login_positive(page:Page):
    page.goto("/home")
    auth_page = AuthPage(page)
    auth_page.login_link.click()
    auth_page.login(exists_user())
    expect(auth_page.page).to_have_url(re.compile(r"/contacts$"))


def test_registration_positive(page:Page):
    page.goto("/home")
    auth_page = AuthPage(page)
    auth_page.login_link.click()
    auth_page.registration(new_user())
    expect(ContactPages(auth_page.page).no_contacts_here_message).to_be_visible()



@pytest.mark.parametrize(
    "changes",
    [
        pytest.param({"email":""}, id="empty email"),
        pytest.param({"email":"hjosdcj.ndnfd"}, id="email without @"),
        pytest.param({"email":"@fhfjfj.fjf"}, id="email without symbols"),
        pytest.param({"email":"vjfjf123@"}, id="email without domain"),
        pytest.param({"password":"QWERTY123!"}, id="without lowercase"),
        pytest.param({"password":"qwerty123!"}, id="without uppercase"),
        pytest.param({"password":"qwerty!"}, id="without digits"),
        pytest.param({"password":"qwerty123"}, id="without special symbol"),
        pytest.param({"password":"qwer12!"}, id="length < 8 symbols"),
        pytest.param({"password":"qwerбб123!"}, id="wrong language"),
    ],
)

def test_registration_negative(page:Page, user, changes):
    page.goto("/home")
    auth_page = AuthPage(page)
    auth_page.login_link.click()
    auth_page.registration(replace(user, **changes))
    expect(auth_page.error_message).to_be_visible()