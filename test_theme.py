import pytest
import os
from playwright.sync_api import Page, expect

BASE_URL = os.getenv('BASE_URL', 'http://localhost:3000')

def test_initial_dark_mode(page: Page):
    # Emulate dark mode
    page.emulate_media(color_scheme='dark')
    page.goto(BASE_URL)
    page.add_style_tag(content="* { transition: none !important; }")

    # Check if data-theme is dark
    expect(page.locator('html')).to_have_attribute('data-theme', 'dark')

    # Check button text and aria-label
    button = page.locator('#theme-toggle')
    expect(button).to_have_text('Switch to Light Mode')
    expect(button).to_have_attribute('aria-label', 'Switch to light mode')

    # Check background color
    body = page.locator('body')
    expect(body).to_have_css('background-color', 'rgb(18, 18, 18)')

def test_toggle_to_light_mode(page: Page):
    page.goto(BASE_URL)
    page.add_style_tag(content="* { transition: none !important; }")

    # Ensure it's dark first
    page.evaluate("document.documentElement.setAttribute('data-theme', 'dark')")
    # Need to update button text too if we manually change attribute without clicking
    # but the script only updates on click or initialization.
    # Actually, it's better to just ensure we start from a known state by clicking if needed
    # or just reload with emulation.

    page.emulate_media(color_scheme='dark')
    page.goto(BASE_URL)
    expect(page.locator('html')).to_have_attribute('data-theme', 'dark')

    # Click toggle
    page.click('#theme-toggle')

    # Check if data-theme is light
    expect(page.locator('html')).to_have_attribute('data-theme', 'light')

    # Check button text and aria-label
    button = page.locator('#theme-toggle')
    expect(button).to_have_text('Switch to Dark Mode')
    expect(button).to_have_attribute('aria-label', 'Switch to dark mode')

    # Check background color
    body = page.locator('body')
    expect(body).to_have_css('background-color', 'rgb(255, 255, 255)')

def test_persistence(page: Page):
    # Start with a clean slate but controlled
    page.emulate_media(color_scheme='dark')
    page.goto(BASE_URL)
    page.add_style_tag(content="* { transition: none !important; }")
    expect(page.locator('html')).to_have_attribute('data-theme', 'dark')

    # Switch to light mode
    page.click('#theme-toggle')
    expect(page.locator('html')).to_have_attribute('data-theme', 'light')

    # Reload page
    page.reload()

    # Check if light mode is still active
    expect(page.locator('html')).to_have_attribute('data-theme', 'light')

def test_initial_light_mode_system_preference(page: Page):
    # Emulate light mode system preference
    page.emulate_media(color_scheme='light')
    page.goto(BASE_URL)
    page.add_style_tag(content="* { transition: none !important; }")

    # Check if data-theme is light
    expect(page.locator('html')).to_have_attribute('data-theme', 'light')
