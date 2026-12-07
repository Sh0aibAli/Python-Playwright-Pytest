from playwright.sync_api import Page, expect

class LoginPage:
    def __init__(self, page: Page):
        self.page = page
         # Login form locators
        self.username_input = page.get_by_role("textbox", name="Username")
        self.password_input = page.get_by_role("textbox", name="Password")
        self.login_button = page.get_by_role("button", name="Submit")

        # Post-login & error locators
        self.success_message = page.locator(".post-content")
        self.logout_button = page.get_by_role("link", name="Log out")
        self.error_message = page.locator("#error")

    def navigate(self, url: str):
        self.page.goto(url)

    def login(self, username: str, password: str):
        self.username_input.fill(username)
        self.password_input.fill(password)
        self.login_button.click()

    def logout(self):
        self.logout_button.click()    
