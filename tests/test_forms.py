"""Tests for login and registration form behavior."""

from playwright.sync_api import expect

from pages.forms_page import FormsPage


def test_successful_login(forms_page: FormsPage) -> None:
    forms_page.submit_login("tester", "password123")

    expect(forms_page.login_message).to_be_visible()
    expect(forms_page.login_message).to_have_text(
        "Login successful! Welcome, tester."
    )


def test_login_rejects_invalid_credentials(forms_page: FormsPage) -> None:
    forms_page.submit_login("invalid-user", "wrong-password")

    expect(forms_page.login_message).to_be_visible()
    expect(forms_page.login_message).to_have_text(
        "Invalid credentials. Try username: tester, password: password123"
    )
    expect(forms_page.login_message).to_have_class("form-message error")


def test_login_required_fields_are_marked_required(forms_page: FormsPage) -> None:
    expect(forms_page.login_username).to_have_attribute("required", "")
    expect(forms_page.login_password).to_have_attribute("required", "")


def test_empty_login_submission_shows_error(forms_page: FormsPage) -> None:
    forms_page.login_submit.click()

    expect(forms_page.login_message).to_be_visible()
    expect(forms_page.login_message).to_have_class("form-message error")


def test_registration_required_fields_are_marked_required(
    forms_page: FormsPage,
) -> None:
    expect(forms_page.registration_first_name).to_have_attribute("required", "")
    expect(forms_page.registration_last_name).to_have_attribute("required", "")
    expect(forms_page.registration_email).to_have_attribute("required", "")
    expect(forms_page.registration_country).to_have_attribute("required", "")


def test_empty_registration_submission_shows_required_fields_error(
    forms_page: FormsPage,
) -> None:
    forms_page.registration_submit.click()

    expect(forms_page.registration_message).to_be_visible()
    expect(forms_page.registration_message).to_have_text(
        "Please fill in all required fields."
    )
    expect(forms_page.registration_message).to_have_class("form-message error")


def test_successful_registration(forms_page: FormsPage) -> None:
    forms_page.submit_registration(
        first_name="Jane",
        last_name="Doe",
        email="jane.doe@example.com",
        country="us",
    )

    expect(forms_page.registration_message).to_be_visible()
    expect(forms_page.registration_message).to_have_text(
        "Registration successful for Jane Doe!"
    )
