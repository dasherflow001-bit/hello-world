import os
import pytest
from playwright.sync_api import sync_playwright, expect

BASE_URL = os.getenv("BASE_URL", "http://localhost:3000")

@pytest.fixture(scope="session")
def browser():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        yield browser
        browser.close()

@pytest.fixture
def page(browser):
    context = browser.new_context()
    page = context.new_page()
    yield page
    context.close()

def disable_transitions(page):
    page.add_style_tag(content="* { transition: none !important; }")

def test_default_theme_is_dark(page):
    page.goto(BASE_URL)
    disable_transitions(page)

    html = page.locator("html")
    expect(html).to_have_attribute("data-theme", "dark")

    body = page.locator("body")
    # Check background color (approximate for #121212)
    bg_color = body.evaluate("el => getComputedStyle(el).backgroundColor")
    assert bg_color == "rgb(18, 18, 18)"

    toggle_btn = page.locator("#theme-toggle")
    expect(toggle_btn).to_have_text("Switch to Light Mode")

def test_toggle_theme_to_light(page):
    page.goto(BASE_URL)
    disable_transitions(page)

    toggle_btn = page.locator("#theme-toggle")
    toggle_btn.click()

    html = page.locator("html")
    expect(html).to_have_attribute("data-theme", "light")

    body = page.locator("body")
    bg_color = body.evaluate("el => getComputedStyle(el).backgroundColor")
    assert bg_color == "rgb(255, 255, 255)"

    expect(toggle_btn).to_have_text("Switch to Dark Mode")

def test_theme_persistence(page):
    page.goto(BASE_URL)
    disable_transitions(page)

    toggle_btn = page.locator("#theme-toggle")
    toggle_btn.click() # Switch to light

    expect(page.locator("html")).to_have_attribute("data-theme", "light")

    # Reload page
    page.reload()
    disable_transitions(page)

    expect(page.locator("html")).to_have_attribute("data-theme", "light")
    expect(page.locator("#theme-toggle")).to_have_text("Switch to Dark Mode")

if __name__ == "__main__":
    # For manual execution if needed
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        os.makedirs("/home/jules/verification", exist_ok=True)
        print("Capturing screenshots...")
        page.goto(BASE_URL)
        disable_transitions(page)
        page.screenshot(path="/home/jules/verification/screenshot_dark.png")
        print("Captured screenshot_dark.png")

        page.click("#theme-toggle")
        page.screenshot(path="/home/jules/verification/screenshot_light.png")
        print("Captured screenshot_light.png")

        browser.close()
