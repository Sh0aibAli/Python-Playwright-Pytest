import re

from playwright.sync_api import expect

LOGIN_URL = "https://practicetestautomation.com/practice-test-login/"

def test_valid_login(login_page):
    login_page.navigate(LOGIN_URL)
    login_page.login("student", "Password123")

    # Verify new page URL contains practicetestautomation.com/logged-in-successfully/
    expect(login_page.page).to_have_url(re.compile(r".*practicetestautomation.com/logged-in-successfully/"))

    # Verify new page contains expected text ('Congratulations' or 'successfully logged in')
    expect(login_page.success_message).to_contain_text("Congratulations")
    expect(login_page.success_message).to_contain_text("successfully logged in")

    # Verify button Log out is displayed on the new page
    expect(login_page.logout_button).to_be_visible()

def test_negative_username(login_page):
    login_page.navigate(LOGIN_URL)
    login_page.login("incorrectUser", "Password123")

    # Verify error message is displayed and text matches
    expect(login_page.error_message).to_be_visible()
    expect(login_page.error_message).to_have_text("Your username is invalid!")

def test_negative_password(login_page):
    login_page.navigate(LOGIN_URL)
    login_page.login("student", "incorrectPassword")

    # Verify error message is displayed and text matches
    expect(login_page.error_message).to_be_visible()
    expect(login_page.error_message).to_have_text("Your password is invalid!")    

