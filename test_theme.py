import os
import pytest
from playwright.sync_api import sync_playwright, expect

BASE_URL = os.environ.get("BASE_URL", "http://localhost:3000")

@pytest.fixture(scope="module")
def browser():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        yield browser
        browser.close()

def test_dark_mode_default(browser):
    page = browser.new_page()
    page.goto(BASE_URL)
    # Disable transitions for reliable testing
    page.add_style_tag(content="* { transition: none !important; }")

    # Check if data-theme is dark
    html = page.locator('html')
    expect(html).to_have_attribute('data-theme', 'dark')

    # Check background color
    body = page.locator('body')
    expect(body).to_have_css('background-color', 'rgb(18, 18, 18)')

    # Check button text
    btn = page.locator('#theme-toggle')
    expect(btn).to_have_text('Switch to Light Mode')

    page.screenshot(path="dark_mode_default.png")
    page.close()

def test_theme_toggle(browser):
    page = browser.new_page()
    page.goto(BASE_URL)
    page.add_style_tag(content="* { transition: none !important; }")

    btn = page.locator('#theme-toggle')
    btn.click()

    # Check if data-theme is light
    html = page.locator('html')
    expect(html).to_have_attribute('data-theme', 'light')

    # Check background color
    body = page.locator('body')
    expect(body).to_have_css('background-color', 'rgb(255, 255, 255)')

    # Check button text
    expect(btn).to_have_text('Switch to Dark Mode')

    page.screenshot(path="light_mode_toggled.png")
    page.close()

def test_theme_persistence(browser):
    page = browser.new_page()
    page.goto(BASE_URL)
    page.add_style_tag(content="* { transition: none !important; }")

    btn = page.locator('#theme-toggle')
    btn.click() # Switch to light

    # Reload page
    page.reload()
    page.add_style_tag(content="* { transition: none !important; }")

    # Check if still light
    html = page.locator('html')
    expect(html).to_have_attribute('data-theme', 'light')

    page.close()
