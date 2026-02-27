import os
import pytest
from playwright.sync_api import Page, expect

BASE_URL = os.getenv("BASE_URL", "http://localhost:3000")

def test_theme_toggle(page: Page):
    # Go to the page
    page.goto(BASE_URL)

    # Inject style to disable transitions for reliable testing
    page.add_style_tag(content="* { transition: none !important; }")

    # Check if default theme is applied (could be light or dark depending on system preference in CI)
    # But our code defaults to dark if it can't determine or if matches media dark.
    # In headless browser it usually defaults to light if not specified.

    html = page.locator("html")
    current_theme = html.get_attribute("data-theme")
    assert current_theme in ["light", "dark"]

    # Force dark mode to test switch
    if current_theme == "light":
        page.locator("#theme-toggle").click()

    expect(html).to_have_attribute("data-theme", "dark")

    # Verify dark mode styles (background-color)
    bg_color = page.evaluate("getComputedStyle(document.body).backgroundColor")
    assert bg_color == "rgb(18, 18, 18)"

    # Check button text
    toggle = page.locator("#theme-toggle")
    expect(toggle).to_have_text("Switch to Light Mode")

    # Screenshot dark mode
    os.makedirs("screenshots", exist_ok=True)
    page.screenshot(path="screenshots/dark_mode.png")

    # Click toggle to switch to light mode
    toggle.click()

    # Check if theme is light
    expect(html).to_have_attribute("data-theme", "light")

    # Verify light mode styles
    bg_color_light = page.evaluate("getComputedStyle(document.body).backgroundColor")
    assert bg_color_light == "rgb(255, 255, 255)"

    # Check button text
    expect(toggle).to_have_text("Switch to Dark Mode")

    # Screenshot light mode
    page.screenshot(path="screenshots/light_mode.png")

    # Click toggle to switch back to dark mode
    toggle.click()
    expect(html).to_have_attribute("data-theme", "dark")

def test_system_preference_dark(browser):
    context = browser.new_context(color_scheme="dark")
    page = context.new_page()
    page.goto(BASE_URL)
    html = page.locator("html")
    expect(html).to_have_attribute("data-theme", "dark")
    context.close()

def test_system_preference_light(browser):
    context = browser.new_context(color_scheme="light")
    page = context.new_page()
    page.goto(BASE_URL)
    html = page.locator("html")
    expect(html).to_have_attribute("data-theme", "light")
    context.close()

def test_persistence(page: Page):
    page.goto(BASE_URL)
    page.add_style_tag(content="* { transition: none !important; }")

    html = page.locator("html")
    initial_theme = html.get_attribute("data-theme")
    new_theme = "light" if initial_theme == "dark" else "dark"

    toggle = page.locator("#theme-toggle")

    # Switch theme
    toggle.click()
    expect(html).to_have_attribute("data-theme", new_theme)

    # Reload page
    page.reload()
    page.add_style_tag(content="* { transition: none !important; }")

    # Theme should persist
    expect(html).to_have_attribute("data-theme", new_theme)
