"""Page object for the login and registration forms."""

from playwright.sync_api import Locator, Page


class FormsPage:
    """Encapsulates interactions with QA Practice Hub's forms."""

    url = "https://qapracticehub.com/#forms"

    def __init__(self, page: Page) -> None:
        self.page = page
        self.login_username: Locator = page.get_by_test_id("login-username")
        self.login_password: Locator = page.get_by_test_id("login-password")
        self.login_submit: Locator = page.get_by_test_id("login-submit")
        self.login_message: Locator = page.get_by_test_id("login-message")
        self.registration_first_name: Locator = page.get_by_test_id("reg-firstname")
        self.registration_last_name: Locator = page.get_by_test_id("reg-lastname")
        self.registration_email: Locator = page.get_by_test_id("reg-email")
        self.registration_country: Locator = page.get_by_test_id("reg-country")
        self.registration_submit: Locator = page.get_by_test_id("register-submit")
        self.registration_message: Locator = page.get_by_test_id("register-message")

    def open(self) -> None:
        """Open the forms and dismiss the cookie banner when it is present."""
        self.page.goto(self.url)
        self.page.get_by_role("heading", name="Login & Registration Forms").wait_for()

        accept_cookies = self.page.get_by_test_id("cookie-accept")
        if accept_cookies.is_visible():
            accept_cookies.click()

    def submit_login(self, username: str, password: str) -> None:
        """Fill and submit the login form."""
        self.login_username.fill(username)
        self.login_password.fill(password)
        self.login_submit.click()

    def submit_registration(
        self,
        first_name: str,
        last_name: str,
        email: str,
        country: str,
    ) -> None:
        """Fill and submit the registration form."""
        self.registration_first_name.fill(first_name)
        self.registration_last_name.fill(last_name)
        self.registration_email.fill(email)
        self.registration_country.select_option(value=country)
        self.registration_submit.click()
