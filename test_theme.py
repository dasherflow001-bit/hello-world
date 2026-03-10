import os
import pytest
from playwright.sync_api import expect

BASE_URL = os.environ.get("BASE_URL", "http://localhost:3000")

@pytest.fixture(scope="session")
def browser_context_args(browser_context_args):
    return {
        **browser_context_args,
        "color_scheme": "dark"
    }

@pytest.fixture(autouse=True)
def setup_page(page):
    # Go to the page before each test
    page.goto(BASE_URL)
    # Inject style to disable transitions for faster and more reliable testing
    page.add_style_tag(content="* { transition: none !important; }")

def test_default_dark_mode(page):
    """Verify the default theme is dark when system preference is dark."""
    html = page.locator("html")
    expect(html).to_have_attribute("data-theme", "dark")

    # Check background color of body
    body = page.locator("body")
    expect(body).to_have_css("background-color", "rgb(18, 18, 18)")

    # Check text color of body
    expect(body).to_have_css("color", "rgb(255, 255, 255)")

    # Check button text
    btn = page.locator("#theme-toggle")
    expect(btn).to_have_text("Switch to light mode")

def test_theme_toggle(page):
    """Verify theme toggling works."""
    btn = page.locator("#theme-toggle")
    html = page.locator("html")
    body = page.locator("body")

    # Initially dark (due to fixture)
    expect(html).to_have_attribute("data-theme", "dark")

    # Toggle to light
    btn.click()
    expect(html).to_have_attribute("data-theme", "light")
    expect(body).to_have_css("background-color", "rgb(255, 255, 255)")
    expect(body).to_have_css("color", "rgb(18, 18, 18)")
    expect(btn).to_have_text("Switch to dark mode")

    # Toggle back to dark
    btn.click()
    expect(html).to_have_attribute("data-theme", "dark")
    expect(body).to_have_css("background-color", "rgb(18, 18, 18)")
    expect(btn).to_have_text("Switch to light mode")

def test_persistence(page):
    """Verify theme preference persists across reloads."""
    btn = page.locator("#theme-toggle")
    html = page.locator("html")

    # Ensure we start fresh (clear localStorage is handled by fresh context usually,
    # but let's just toggle and reload)

    # Change to light mode
    btn.click()
    expect(html).to_have_attribute("data-theme", "light")

    # Reload page
    page.reload()
    # Re-inject transition-disabling style after reload
    page.add_style_tag(content="* { transition: none !important; }")

    # Check if it's still light
    expect(html).to_have_attribute("data-theme", "light")

    # Change back to dark mode
    btn = page.locator("#theme-toggle")
    btn.click()
    expect(html).to_have_attribute("data-theme", "dark")

    # Reload page
    page.reload()
    page.add_style_tag(content="* { transition: none !important; }")

    # Check if it's still dark
    expect(html).to_have_attribute("data-theme", "dark")

def test_system_preference_light(browser):
    """Verify system preference is respected if no localStorage value is set."""
    # Launch with light preference
    context = browser.new_context(color_scheme="light")
    page = context.new_page()
    page.goto(BASE_URL)
    page.add_style_tag(content="* { transition: none !important; }")

    html = page.locator("html")
    expect(html).to_have_attribute("data-theme", "light")
    context.close()

def test_system_preference_dark(browser):
    """Verify system preference is respected if no localStorage value is set."""
    # Launch with dark preference
    context = browser.new_context(color_scheme="dark")
    page = context.new_page()
    page.goto(BASE_URL)
    page.add_style_tag(content="* { transition: none !important; }")

    html = page.locator("html")
    expect(html).to_have_attribute("data-theme", "dark")
    context.close()
