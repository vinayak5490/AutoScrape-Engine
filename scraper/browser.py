from playwright.async_api import async_playwright
from scraper.config import HEADLESS

async def get_browser():
    playwright = await async_playwright().start()
    browser = await playwright.chromium.launch(headless=HEADLESS)
    context = await browser.new_context()
    page = await context.new_page()
    return playwright, browser, page 