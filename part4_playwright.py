"""Part 4: Playwright code (Chromium). If Chromium is missing when a task starts, it installs it itself."""
import asyncio
import subprocess
import sys

READY = {"ok": False}                         # remembered after the first successful start


def _install_chromium() -> str:
    """Runs 'playwright install chromium' with this server's own Python. Returns an error text, or ''."""
    r = subprocess.run([sys.executable, "-m", "playwright", "install", "chromium"],
                       capture_output=True, text=True, timeout=900)
    if r.returncode != 0:
        return ((r.stderr or r.stdout) or "unknown error").strip()[-200:]
    return ""


class Browser:
    def __init__(self, pw, browser, page):
        self.pw = pw
        self.browser = browser
        self.page = page

    async def goto(self, url):
        await self.page.goto(url, wait_until="domcontentloaded", timeout=30000)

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
    args = ["--no-sandbox", "--disable-dev-shm-usage"]

    for attempt in range(2):
        pw = await async_playwright().start()
        try:
            browser = await pw.chromium.launch(headless=True, args=args)
            page = await browser.new_page()
            READY["ok"] = True
            return Browser(pw, browser, page)
        except Exception as e:
            await pw.stop()
            if attempt == 0 and not READY["ok"]:
                # Chromium is missing: install it once, then try again.
                err = await asyncio.to_thread(_install_chromium)
                if err:
                    raise RuntimeError("Chromium install failed: " + err) from e
                continue
            raise RuntimeError("Chromium browser could not start: " + str(e)[:200]) from e
