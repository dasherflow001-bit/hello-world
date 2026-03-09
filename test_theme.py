import os
import pytest
from playwright.sync_api import Page, expect

BASE_URL = os.getenv("BASE_URL", "http://localhost:3000")

@pytest.fixture(scope="function")
def context(browser):
    context = browser.new_context(color_scheme="dark")
    yield context
    context.close()

@pytest.fixture(scope="function")
def page(context):
    return context.new_page()

@pytest.fixture(autouse=True)
def disable_transitions(page: Page):
    def _disable():
        page.add_style_tag(content="* { transition: none !important; }")
    return _disable

def test_initial_theme_is_dark(page: Page, disable_transitions):
    page.goto(BASE_URL)
    disable_transitions()
    html = page.locator("html")
    expect(html).to_have_attribute("data-theme", "dark")

    body = page.locator("body")
    expect(body).to_have_css("background-color", "rgb(18, 18, 18)")
    expect(body).to_have_css("color", "rgb(255, 255, 255)")

def test_theme_toggle(page: Page, disable_transitions):
    page.goto(BASE_URL)
    disable_transitions()

    toggle_btn = page.locator("#theme-toggle")

    # Switch to light mode
    toggle_btn.click()
    html = page.locator("html")
    expect(html).to_have_attribute("data-theme", "light")

    body = page.locator("body")
    expect(body).to_have_css("background-color", "rgb(255, 255, 255)")
    expect(body).to_have_css("color", "rgb(0, 0, 0)")

    expect(toggle_btn).to_have_text("Switch to dark mode")

    # Switch back to dark mode
    toggle_btn.click()
    expect(html).to_have_attribute("data-theme", "dark")
    expect(body).to_have_css("background-color", "rgb(18, 18, 18)")
    expect(toggle_btn).to_have_text("Switch to light mode")

def test_theme_persistence(page: Page, disable_transitions):
    page.goto(BASE_URL)
    disable_transitions()

    toggle_btn = page.locator("#theme-toggle")
    toggle_btn.click() # Set to light

    page.reload()
    disable_transitions()

    html = page.locator("html")
    expect(html).to_have_attribute("data-theme", "light")

def test_system_preference_light(browser, disable_transitions):
    context = browser.new_context(color_scheme="light")
    page = context.new_page()
    page.goto(BASE_URL)
    disable_transitions()

    html = page.locator("html")
    expect(html).to_have_attribute("data-theme", "light")
    context.close()
