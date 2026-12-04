import asyncio
from playwright.async_api import async_playwright
from login import page_login

async def main():

    print("automatizando cancha inder")
    print("Espere un momento mientras se ejecuta el código")

    async with async_playwright() as p:
        browser = await p.chromium.launch(
            headless=False,
            args=["--disable-blink-features=AutomationControlled"]
        )
        context = await browser.new_context(
            user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36"
        )

        # step 1
        await page_login(context)
        await browser.close()


if __name__ == "__main__":
    asyncio.run(main())
