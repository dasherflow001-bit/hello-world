import os
import pytest
from playwright.sync_api import Page, expect

BASE_URL = os.getenv("BASE_URL", "http://localhost:3000")

def test_theme_toggle(page: Page):
    page.goto(BASE_URL)

    html = page.locator("html")
    toggle_button = page.locator("#theme-toggle")

    # Initial state
    initial_theme = html.get_attribute("data-theme")
    assert initial_theme in ["light", "dark"]

    # Toggle theme
    toggle_button.click()
    new_theme = html.get_attribute("data-theme")
    assert new_theme != initial_theme

    # Check button text/aria-label
    expected_text = "Switch to Light Mode" if new_theme == "dark" else "Switch to Dark Mode"
    expect(toggle_button).to_have_text(expected_text)
    expect(toggle_button).to_have_attribute("aria-label", expected_text)

    # Toggle back
    toggle_button.click()
    assert html.get_attribute("data-theme") == initial_theme

def test_theme_persistence(page: Page):
    page.goto(BASE_URL)
    html = page.locator("html")

    # Set theme in localStorage
    page.evaluate("localStorage.setItem('theme', 'light')")
    page.reload()
    expect(html).to_have_attribute("data-theme", "light")

    page.evaluate("localStorage.setItem('theme', 'dark')")
    page.reload()
    expect(html).to_have_attribute("data-theme", "dark")

def test_visual_theme(page: Page):
    page.goto(BASE_URL)
    html = page.locator("html")
    toggle_button = page.locator("#theme-toggle")

    # Force Dark mode
    page.evaluate("localStorage.setItem('theme', 'dark')")
    page.reload()
    page.wait_for_timeout(500) # Wait for transition

    # Check background color
    bg_color = page.evaluate("getComputedStyle(document.body).backgroundColor")
    # #121212 is rgb(18, 18, 18)
    assert bg_color == "rgb(18, 18, 18)"

    os.makedirs("verification", exist_ok=True)
    page.screenshot(path="verification/dark_mode.png")

    # Switch to Light mode
    toggle_button.click()
    page.wait_for_timeout(500)

    bg_color = page.evaluate("getComputedStyle(document.body).backgroundColor")
    assert bg_color == "rgb(255, 255, 255)"
    page.screenshot(path="verification/light_mode.png")
