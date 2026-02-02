import asyncio
from scraper.browser import get_browser
from scraper.config import TARGET_URL, TIMEOUT

async def scrape_page():
    playwright, browser, page = await get_browser()

    try:
        await page.goto(TARGET_URL, timeout=TIMEOUT)
        await page.wait_for_load_state("networkidle")

        # books.toscrape.com uses `article.product_pod` for each book
        items = await page.query_selector_all("article.product_pod")

        results = []
        for item in items:
            # Title is on the <a> element inside <h3> as the `title` attribute
            a_el = await item.query_selector("h3 > a")
            if a_el:
                title = await a_el.get_attribute("title")
                if not title:
                    title = await a_el.inner_text()
            else:
                title = ""

            # Price uses the `price_color` class
            price_el = await item.query_selector("p.price_color")
            price = await price_el.inner_text() if price_el else ""

            results.append({"title": title.strip() if title else "", "price": price.strip() if price else ""})

        return results

    finally:
        await browser.close()
        await playwright.stop()
