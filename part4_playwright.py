"""Part 4: the browser (Chromium with Playwright). If Chromium is missing when a task starts, it installs it itself.
It counts the data the browser downloads and uploads (in MB) and reports it to Part 6, which keeps the user's credits."""
import asyncio
import subprocess
import sys

import part6_checker as part6

READY = {"ok": False}                         # remembered after the first successful start


def _install_chromium() -> str:
    """Runs 'playwright install chromium' with this server's own Python. Returns an error text, or ''."""
    r = subprocess.run([sys.executable, "-m", "playwright", "install", "chromium"],
                       capture_output=True, text=True, timeout=900)
    if r.returncode != 0:
        return ((r.stderr or r.stdout) or "unknown error").strip()[-200:]
    return ""


def _report_mb(job, mb: float) -> None:
    """Part 4 -> Part 6: the data used by this task (MB). Part 6 turns it into credits."""
    fn = getattr(part6, "add_data_mb", None)
    if fn is None:
        print("[part4] part6 has no add_data_mb yet", flush=True)
        return
    try:
        fn(job, mb)
    except Exception as e:
        print(f"[part4] report to part6 failed: {e}", flush=True)


class Browser:
    def __init__(self, pw, browser, page, cdp, job=None):
        self.pw = pw
        self.browser = browser
        self.page = page
        self.cdp = cdp
        self.job = job
        self.pending_bytes = 0                # data used since the last report to Part 6

    # ---- data counting (bytes) ----
    def _on_loaded(self, params: dict) -> None:
        """A download has finished: count what came in over the network."""
        self.pending_bytes += int(params.get("encodedDataLength") or 0)

    def _on_request(self, request) -> None:
        """The browser sends something (a form, a message): count what went out."""
        body = request.post_data_buffer
        if body:
            self.pending_bytes += len(body)

    def flush(self) -> None:
        """Sends the data used so far (in MB) to Part 6, then starts counting again."""
        if self.pending_bytes and self.job is not None:
            mb = self.pending_bytes / (1024 * 1024)
            self.pending_bytes = 0
            _report_mb(self.job, mb)

    # ---- actions ----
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
        result = await self.page.evaluate(js)
        self.flush()                          # report the data used by this step
        return result

    async def close(self):
        self.flush()                          # the last data of the task
        try:
            if self.browser:
                await self.browser.close()
        finally:
            if self.pw:
                await self.pw.stop()


async def open(job=None):
    from playwright.async_api import async_playwright
    args = ["--no-sandbox", "--disable-dev-shm-usage"]

    for attempt in range(2):
        pw = await async_playwright().start()
        browser = None
        try:
            browser = await pw.chromium.launch(headless=True, args=args)
            page = await browser.new_page()
            cdp = await page.context.new_cdp_session(page)
            await cdp.send("Network.enable")
            b = Browser(pw, browser, page, cdp, job)
            cdp.on("Network.loadingFinished", b._on_loaded)     # downloads
            page.on("request", b._on_request)                   # uploads
            READY["ok"] = True
            return b
        except Exception as e:
            if browser:
                try:
                    await browser.close()
                except Exception:
                    pass
            await pw.stop()
            if attempt == 0 and not READY["ok"]:
                # Chromium is missing: install it once, then try again.
                err = await asyncio.to_thread(_install_chromium)
                if err:
                    raise RuntimeError("Chromium install failed: " + err) from e
                continue
            raise RuntimeError("Chromium browser could not start: " + str(e)[:200]) from e
