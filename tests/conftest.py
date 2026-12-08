"""Shared browser and page fixtures."""

from typing import Generator

import pytest
from playwright.sync_api import Browser, Page, sync_playwright

from pages.forms_page import FormsPage


@pytest.fixture(scope="session")
def browser() -> Generator[Browser, None, None]:
    """Launch Google Chrome once for the test session."""
    with sync_playwright() as playwright:
        browser_instance = playwright.chromium.launch(channel="chrome", headless=True)
        try:
            yield browser_instance
        finally:
            browser_instance.close()


@pytest.fixture
def forms_page(browser: Browser) -> Generator[FormsPage, None, None]:
    """Create a fresh page and open the forms for each test."""
    page: Page = browser.new_page()
    page_object = FormsPage(page)
    page_object.open()
    try:
        yield page_object
    finally:
        page.close()
