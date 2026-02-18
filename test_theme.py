import pytest
import os
from playwright.sync_api import sync_playwright

BASE_URL = os.getenv("BASE_URL", "http://localhost:3000")

def test_default_theme_is_dark():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()
        page.goto(BASE_URL)

        # Check data-theme attribute on <html>
        theme = page.evaluate("document.documentElement.getAttribute('data-theme')")
        assert theme == "dark"

        # Check computed styles for body
        bg_color = page.evaluate("getComputedStyle(document.body).backgroundColor")
        # #121212 is rgb(18, 18, 18)
        assert bg_color == "rgb(18, 18, 18)"

        # Check button text
        button_text = page.inner_text("#theme-toggle")
        assert button_text == "Switch to Light Mode"

        browser.close()

def test_theme_toggle():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()
        page.goto(BASE_URL)

        # Click toggle
        page.click("#theme-toggle")

        # Wait for transition (0.3s)
        page.wait_for_timeout(500)

        # Check light theme
        theme = page.evaluate("document.documentElement.getAttribute('data-theme')")
        assert theme == "light"
        bg_color = page.evaluate("getComputedStyle(document.body).backgroundColor")
        assert bg_color == "rgb(255, 255, 255)"

        button_text = page.inner_text("#theme-toggle")
        assert button_text == "Switch to Dark Mode"

        # Click toggle again
        page.click("#theme-toggle")
        page.wait_for_timeout(500)

        # Check dark theme
        theme = page.evaluate("document.documentElement.getAttribute('data-theme')")
        assert theme == "dark"
        bg_color = page.evaluate("getComputedStyle(document.body).backgroundColor")
        assert bg_color == "rgb(18, 18, 18)"

        browser.close()

def test_persistence():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()
        page.goto(BASE_URL)

        # Set to light theme
        page.click("#theme-toggle")
        page.wait_for_timeout(500)

        # Reload page
        page.reload()

        # Check if light theme persists
        theme = page.evaluate("document.documentElement.getAttribute('data-theme')")
        assert theme == "light"

        browser.close()

def test_aria_labels():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()
        page.goto(BASE_URL)

        # Default dark theme
        aria_label = page.get_attribute("#theme-toggle", "aria-label")
        assert aria_label == "Toggle light mode"

        # Switch to light
        page.click("#theme-toggle")
        aria_label = page.get_attribute("#theme-toggle", "aria-label")
        assert aria_label == "Toggle dark mode"

        browser.close()
