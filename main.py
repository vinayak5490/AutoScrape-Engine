import asyncio
from scraper.scraper import scrape_page
from scraper.exporter import export_data

async def main():
    data = await scrape_page()
    export_data(data)
    print(f"Scraped {len(data)} items successfully.")

if __name__ == "__main__":
    asyncio.run(main())
