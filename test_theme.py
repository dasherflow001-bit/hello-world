import pytest
from playwright.sync_api import Page, expect
import os

BASE_URL = os.getenv("BASE_URL", "http://localhost:3000")

def setup_test(page: Page):
    page.goto(BASE_URL)
    # Disable transitions for more reliable testing
    page.add_style_tag(content="* { transition: none !important; }")

def test_default_theme_is_dark(page: Page):
    setup_test(page)
    # Check if html has data-theme="dark" (our implementation default)
    expect(page.locator("html")).to_have_attribute("data-theme", "dark")
    # Check if background is dark
    expect(page.locator("body")).to_have_css("background-color", "rgb(18, 18, 18)")

def test_toggle_theme(page: Page):
    setup_test(page)
    toggle_button = page.locator("#theme-toggle")

    # Toggle to light mode
    toggle_button.click()
    expect(page.locator("html")).to_have_attribute("data-theme", "light")
    expect(page.locator("body")).to_have_css("background-color", "rgb(255, 255, 255)")
    expect(toggle_button).to_have_text("Switch to dark mode")
    expect(toggle_button).to_have_attribute("aria-label", "Toggle dark mode")

    # Toggle back to dark mode
    toggle_button.click()
    expect(page.locator("html")).to_have_attribute("data-theme", "dark")
    expect(page.locator("body")).to_have_css("background-color", "rgb(18, 18, 18)")
    expect(toggle_button).to_have_text("Switch to light mode")
    expect(toggle_button).to_have_attribute("aria-label", "Toggle light mode")

def test_theme_persistence(page: Page):
    setup_test(page)
    toggle_button = page.locator("#theme-toggle")

    # Switch to light mode
    toggle_button.click()

    # Reload page
    page.reload()
    page.add_style_tag(content="* { transition: none !important; }")

    # Should still be in light mode
    expect(page.locator("html")).to_have_attribute("data-theme", "light")
    expect(page.locator("body")).to_have_css("background-color", "rgb(255, 255, 255)")
