import pytest
from playwright.sync_api import Page, expect
import os

BASE_URL = os.getenv("BASE_URL", "http://localhost:3000")

@pytest.fixture(autouse=True)
def disable_transitions(page: Page):
    def _disable():
        page.add_style_tag(content="* { transition: none !important; }")
    return _disable

def test_initial_theme_is_dark(page: Page, disable_transitions):
    page.goto(BASE_URL)
    disable_transitions()

    # Check if data-theme is dark
    html = page.locator("html")
    expect(html).to_have_attribute("data-theme", "dark")

    # Check background color of body
    body = page.locator("body")
    expect(body).to_have_css("background-color", "rgb(18, 18, 18)")

def test_theme_toggle_to_light(page: Page, disable_transitions):
    page.goto(BASE_URL)
    disable_transitions()

    toggle_btn = page.locator("#theme-toggle")
    toggle_btn.click()

    html = page.locator("html")
    expect(html).to_have_attribute("data-theme", "light")

    body = page.locator("body")
    expect(body).to_have_css("background-color", "rgb(255, 255, 255)")

    expect(toggle_btn).to_have_text("Switch to Dark Mode")

def test_theme_persistence(page: Page, disable_transitions):
    page.goto(BASE_URL)
    disable_transitions()

    toggle_btn = page.locator("#theme-toggle")
    toggle_btn.click() # Switch to light

    page.reload()
    disable_transitions()

    html = page.locator("html")
    expect(html).to_have_attribute("data-theme", "light")

    body = page.locator("body")
    expect(body).to_have_css("background-color", "rgb(255, 255, 255)")
