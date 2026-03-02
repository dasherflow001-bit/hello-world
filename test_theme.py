import os
import pytest
from playwright.sync_api import expect

BASE_URL = os.getenv('BASE_URL', 'http://localhost:3000')

@pytest.fixture(autouse=True)
def disable_transitions(page):
    page.goto(BASE_URL)
    page.add_style_tag(content="* { transition: none !important; }")

def test_default_theme_is_dark(page):
    # The fixture already navigated to BASE_URL and disabled transitions
    html = page.locator('html')
    expect(html).to_have_attribute('data-theme', 'dark')

    # Check background color (approximate for #1a1a1a)
    body = page.locator('body')
    expect(body).to_have_css('background-color', 'rgb(26, 26, 26)')

def test_toggle_theme(page):
    toggle_btn = page.locator('#theme-toggle')

    # Switch to light
    toggle_btn.click()
    html = page.locator('html')
    expect(html).to_have_attribute('data-theme', 'light')
    expect(toggle_btn).to_have_text('Switch to dark theme')

    # Switch back to dark
    toggle_btn.click()
    expect(html).to_have_attribute('data-theme', 'dark')
    expect(toggle_btn).to_have_text('Switch to light theme')

def test_theme_persistence(page):
    toggle_btn = page.locator('#theme-toggle')

    # Switch to light
    toggle_btn.click()
    expect(page.locator('html')).to_have_attribute('data-theme', 'light')

    # Reload page
    page.reload()
    page.add_style_tag(content="* { transition: none !important; }")

    expect(page.locator('html')).to_have_attribute('data-theme', 'light')
    expect(toggle_btn).to_have_text('Switch to dark theme')
