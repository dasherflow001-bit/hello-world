import os
import pytest
from playwright.sync_api import sync_playwright

def test_theme_toggle():
    base_url = os.environ.get("BASE_URL", "http://localhost:3000")
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context(color_scheme="dark")
        page = context.new_page()
        page.goto(base_url)

        html = page.locator("html")
        assert html.get_attribute("data-theme") == "dark"

        button = page.locator("#theme-toggle")
        assert "Switch to Light Mode" in button.text_content()

        button.click()
        assert html.get_attribute("data-theme") == "light"
        assert "Switch to Dark Mode" in button.text_content()

        storage = page.evaluate("localStorage.getItem('theme')")
        assert storage == "light"

        page.reload()
        assert html.get_attribute("data-theme") == "light"

        button.click()
        assert html.get_attribute("data-theme") == "dark"
        storage = page.evaluate("localStorage.getItem('theme')")
        assert storage == "dark"

        browser.close()

if __name__ == "__main__":
    test_theme_toggle()
