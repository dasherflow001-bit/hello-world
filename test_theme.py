import os
import pytest
from playwright.sync_api import Page, expect

BASE_URL = os.environ.get('BASE_URL', 'http://localhost:3000')

@pytest.fixture(scope="function")
def dark_page(browser):
    context = browser.new_context(color_scheme='dark')
    page = context.new_page()
    yield page
    context.close()

@pytest.fixture(scope="function")
def light_page(browser):
    context = browser.new_context(color_scheme='light')
    page = context.new_page()
    yield page
    context.close()

def test_default_theme_respects_dark_preference(dark_page):
    dark_page.goto(BASE_URL)
    expect(dark_page.locator('html')).to_have_attribute('data-theme', 'dark')
    expect(dark_page.locator('body')).to_have_css('background-color', 'rgb(18, 18, 18)')

def test_default_theme_respects_light_preference(light_page):
    light_page.goto(BASE_URL)
    expect(light_page.locator('html')).to_have_attribute('data-theme', 'light')
    expect(light_page.locator('body')).to_have_css('background-color', 'rgb(255, 255, 255)')

def test_theme_toggle(dark_page):
    dark_page.goto(BASE_URL)
    dark_page.click('#theme-toggle')
    expect(dark_page.locator('html')).to_have_attribute('data-theme', 'light')
    expect(dark_page.locator('#theme-toggle')).to_have_text('Switch to Dark Mode')

def test_theme_persistence(dark_page):
    dark_page.goto(BASE_URL)
    dark_page.click('#theme-toggle') # Switch to light
    expect(dark_page.locator('html')).to_have_attribute('data-theme', 'light')

    dark_page.reload()
    expect(dark_page.locator('html')).to_have_attribute('data-theme', 'light')
