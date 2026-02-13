from playwright.sync_api import sync_playwright, expect
import os
import time

def test_theme_toggle(page):
    # Go to the page
    page.goto("http://localhost:3000")
    page.wait_for_timeout(500) # Wait for transition

    # Check initial theme (now defaults to dark)
    html = page.locator("html")
    initial_theme = html.get_attribute("data-theme")
    print(f"Initial theme: {initial_theme}")
    page.screenshot(path="verification/initial_theme.png")

    # Toggle theme
    toggle_button = page.locator("#theme-toggle")
    toggle_button.click()
    page.wait_for_timeout(500) # Wait for transition

    new_theme = html.get_attribute("data-theme")
    print(f"Theme after first toggle: {new_theme}")
    page.screenshot(path="verification/after_toggle.png")

    # Toggle back
    toggle_button.click()
    page.wait_for_timeout(500) # Wait for transition
    final_theme = html.get_attribute("data-theme")
    print(f"Theme after second toggle: {final_theme}")
    page.screenshot(path="verification/after_second_toggle.png")

    # Reload and check persistence
    page.reload()
    page.wait_for_timeout(500) # Wait for transition
    reloaded_theme = html.get_attribute("data-theme")
    print(f"Theme after reload: {reloaded_theme}")
    page.screenshot(path="verification/after_reload.png")

if __name__ == "__main__":
    if not os.path.exists("verification"):
        os.makedirs("verification")
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        try:
            test_theme_toggle(page)
        finally:
            browser.close()
