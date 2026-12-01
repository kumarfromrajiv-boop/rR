"""Part 4: Playwright code (Chromium browser for Render/Linux)."""

class Browser:
    def __init__(self, pw, browser, page):
        self.pw = pw
        self.browser = browser
        self.page = page

    async def goto(self, url):
        await self.page.goto(
            url,
            wait_until="domcontentloaded",
            timeout=30000
        )

    async def click(self, selector):
        await self.page.click(selector, timeout=8000)

    async def type(self, selector, text, enter=False):
        await self.page.fill(selector, text, timeout=8000)

        if enter:
            await self.page.keyboard.press("Enter")

    async def press(self, key):
        await self.page.keyboard.press(key)

    async def evaluate(self, js):
        return await self.page.evaluate(js)

    async def close(self):
        try:
            if self.browser:
                await self.browser.close()
        finally:
            if self.pw:
                await self.pw.stop()


async def open():
    from playwright.async_api import async_playwright

    pw = await async_playwright().start()

    try:
        browser = await pw.chromium.launch(
            headless=True,
            args=[
                "--no-sandbox",
                "--disable-dev-shm-usage"
            ]
        )

        page = await browser.new_page()

        return Browser(pw, browser, page)

    except Exception as e:
        await pw.stop()

        error = str(e)

        if (
            "Executable doesn't exist" in error
            or "playwright install" in error.lower()
        ):
            raise RuntimeError(
                "Chromium browser is missing. "
                "Run: python -m playwright install chromium "
                "during the Render build."
            ) from e

        raise
