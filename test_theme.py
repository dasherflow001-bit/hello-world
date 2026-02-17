import pytest
from playwright.sync_api import Page, expect
import os

BASE_URL = os.getenv("BASE_URL", "http://localhost:3000")

def test_theme_defaults_to_dark(page: Page):
    page.goto(BASE_URL)
    # Check if html data-theme is 'dark'
    expect(page.locator("html")).to_have_attribute("data-theme", "dark")
    # Check button text
    expect(page.locator("#theme-toggle")).to_have_text("Switch to Light Mode")
    # Check body background color (dark mode color)
    page.wait_for_timeout(500)
    bg_color = page.evaluate("getComputedStyle(document.body).backgroundColor")
    assert bg_color == "rgb(26, 26, 26)" # #1a1a1a

def test_theme_toggle_switches_to_light(page: Page):
    page.goto(BASE_URL)
    page.click("#theme-toggle")

    expect(page.locator("html")).to_have_attribute("data-theme", "light")
    expect(page.locator("#theme-toggle")).to_have_text("Switch to Dark Mode")

    page.wait_for_timeout(500)
    bg_color = page.evaluate("getComputedStyle(document.body).backgroundColor")
    assert bg_color == "rgb(255, 255, 255)" # #ffffff

def test_theme_persists_after_reload(page: Page):
    page.goto(BASE_URL)
    # Toggle to light
    page.click("#theme-toggle")
    expect(page.locator("html")).to_have_attribute("data-theme", "light")

    # Reload
    page.reload()
    expect(page.locator("html")).to_have_attribute("data-theme", "light")
    expect(page.locator("#theme-toggle")).to_have_text("Switch to Dark Mode")

def test_screenshot_dark_mode(page: Page):
    page.goto(BASE_URL)
    page.wait_for_timeout(500)
    os.makedirs("verification", exist_ok=True)
    page.screenshot(path="verification/dark_mode.png")
