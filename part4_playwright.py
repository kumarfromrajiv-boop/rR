"""Part 4: Playwright code (Chromium). If Chromium is missing, it installs it itself, and remembers the result."""
import asyncio
import subprocess
import sys

READY = {"ok": False, "detail": ""}          # remembered after the first successful check


def _install_chromium() -> str:
    """Runs 'playwright install chromium' with this server's own Python. Returns an error text, or ''."""
    r = subprocess.run([sys.executable, "-m", "playwright", "install", "chromium"],
                       capture_output=True, text=True, timeout=900)
    if r.returncode != 0:
        return ((r.stderr or r.stdout) or "unknown error").strip()[-200:]
    return ""


async def ensure_chromium():
    """Returns (ok, detail). Checks once; if Chromium is missing, installs it, then checks again."""
    if READY["ok"]:
        return True, ""
    from playwright.async_api import async_playwright
    detail = ""
    for attempt in range(2):
        try:
            async with async_playwright() as p:
                b = await p.chromium.launch(headless=True, args=["--no-sandbox", "--disable-dev-shm-usage"])
                await b.close()
            READY.update(ok=True, detail="")
            return True, ""
        except Exception as e:
            detail = str(e)[:200]
            if attempt == 0:                       # first failure: install Chromium, then try again
                err = await asyncio.to_thread(_install_chromium)
                if err:
                    detail = "Chromium install failed: " + err
                    break
    READY.update(ok=False, detail=detail)
    return False, detail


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
    ok, detail = await ensure_chromium()
    if not ok:
        raise RuntimeError(detail or "Chromium browser is not available on this server.")
    from playwright.async_api import async_playwright
    pw = await async_playwright().start()
    try:
        browser = await pw.chromium.launch(headless=True, args=["--no-sandbox", "--disable-dev-shm-usage"])
        page = await browser.new_page()
    except Exception:
        await pw.stop()
        raise
    return Browser(pw, browser, page)
