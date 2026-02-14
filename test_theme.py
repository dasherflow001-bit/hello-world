import os
import pytest
from playwright.sync_api import Page

BASE_URL = os.getenv("BASE_URL", "http://localhost:3000")

def test_default_theme(page: Page):
    page.goto(BASE_URL)
    # Default should be dark
    assert page.evaluate("document.documentElement.getAttribute('data-theme')") == "dark"
    assert "Switch to Light Mode" in page.inner_text("#theme-toggle")

def test_theme_toggle(page: Page):
    page.goto(BASE_URL)

    # Toggle to light
    page.click("#theme-toggle")
    assert page.evaluate("document.documentElement.getAttribute('data-theme')") == "light"
    assert "Switch to Dark Mode" in page.inner_text("#theme-toggle")

    # Toggle back to dark
    page.click("#theme-toggle")
    assert page.evaluate("document.documentElement.getAttribute('data-theme')") == "dark"
    assert "Switch to Light Mode" in page.inner_text("#theme-toggle")

def test_theme_persistence(page: Page):
    page.goto(BASE_URL)

    # Set to light and reload
    page.click("#theme-toggle")
    assert page.evaluate("document.documentElement.getAttribute('data-theme')") == "light"

    page.reload()
    assert page.evaluate("document.documentElement.getAttribute('data-theme')") == "light"
    assert "Switch to Dark Mode" in page.inner_text("#theme-toggle")
