import os
import pytest
from playwright.sync_api import Page, expect

BASE_URL = os.getenv("BASE_URL", "http://localhost:3000")

@pytest.fixture(autouse=True)
def disable_transitions(page: Page):
    def on_goto(response):
        page.add_style_tag(content="* { transition: none !important; }")
    page.on("load", lambda: page.add_style_tag(content="* { transition: none !important; }"))
    yield

def test_initial_theme_is_dark(page: Page):
    page.goto(BASE_URL)
    expect(page.locator("html")).to_have_attribute("data-theme", "dark")
    expect(page.locator("body")).to_have_css("background-color", "rgb(18, 18, 18)")
    expect(page.locator("#theme-toggle")).to_have_text("Switch to light mode")

def test_theme_toggle_works(page: Page):
    page.goto(BASE_URL)

    # Switch to light
    page.click("#theme-toggle")
    expect(page.locator("html")).to_have_attribute("data-theme", "light")
    expect(page.locator("body")).to_have_css("background-color", "rgb(255, 255, 255)")
    expect(page.locator("#theme-toggle")).to_have_text("Switch to dark mode")

    # Switch back to dark
    page.click("#theme-toggle")
    expect(page.locator("html")).to_have_attribute("data-theme", "dark")
    expect(page.locator("body")).to_have_css("background-color", "rgb(18, 18, 18)")
    expect(page.locator("#theme-toggle")).to_have_text("Switch to light mode")

def test_theme_persistence(page: Page):
    page.goto(BASE_URL)

    # Switch to light
    page.click("#theme-toggle")
    expect(page.locator("html")).to_have_attribute("data-theme", "light")

    # Reload and verify persistence
    page.reload()
    expect(page.locator("html")).to_have_attribute("data-theme", "light")
    expect(page.locator("body")).to_have_css("background-color", "rgb(255, 255, 255)")
    expect(page.locator("#theme-toggle")).to_have_text("Switch to dark mode")

def test_fouc_prevention_script_exists(page: Page):
    page.goto(BASE_URL)
    # Check if the script in head exists
    scripts = page.locator("head script").all_inner_texts()
    assert any("localStorage.getItem('theme')" in s for s in scripts)
