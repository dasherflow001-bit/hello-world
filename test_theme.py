import os
import pytest
from playwright.sync_api import Page, expect

BASE_URL = os.getenv("BASE_URL", "http://localhost:3000")

def disable_transitions(page: Page):
    page.add_style_tag(content="* { transition: none !important; }")

def test_initial_theme_is_dark(page: Page):
    page.goto(BASE_URL)
    disable_transitions(page)
    html = page.locator("html")
    expect(html).to_have_attribute("data-theme", "dark")

    # Check styles (approximate)
    bg_color = page.evaluate("getComputedStyle(document.body).backgroundColor")
    assert "rgb(18, 18, 18)" in bg_color

def test_toggle_theme(page: Page):
    page.goto(BASE_URL)
    disable_transitions(page)
    button = page.locator("#theme-toggle")

    # Initial state (dark)
    expect(button).to_have_text("Switch to Light Mode")

    # Toggle to light
    button.click()
    expect(page.locator("html")).to_have_attribute("data-theme", "light")
    expect(button).to_have_text("Switch to Dark Mode")

    bg_color = page.evaluate("getComputedStyle(document.body).backgroundColor")
    assert "rgb(255, 255, 255)" in bg_color

    # Toggle back to dark
    button.click()
    expect(page.locator("html")).to_have_attribute("data-theme", "dark")
    expect(button).to_have_text("Switch to Light Mode")

def test_theme_persists_after_reload(page: Page):
    page.goto(BASE_URL)
    disable_transitions(page)
    button = page.locator("#theme-toggle")

    # Switch to light
    button.click()
    expect(page.locator("html")).to_have_attribute("data-theme", "light")

    # Reload
    page.reload()
    disable_transitions(page)

    expect(page.locator("html")).to_have_attribute("data-theme", "light")
    expect(button).to_have_text("Switch to Dark Mode")

def test_system_preference_ignored_if_stored(page: Page):
    page.goto(BASE_URL)
    page.evaluate("localStorage.setItem('theme', 'light')")
    page.reload()
    disable_transitions(page)
    expect(page.locator("html")).to_have_attribute("data-theme", "light")

def test_default_is_dark_even_if_system_is_light(page: Page):
    page.emulate_media(color_scheme="light")
    page.goto(BASE_URL)
    disable_transitions(page)
    expect(page.locator("html")).to_have_attribute("data-theme", "dark")
