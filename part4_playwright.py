"""Part 4: the browser (Chromium with Playwright). It opens the website and does every action on it.
Each browser has a slot number (1 to 5), so a problem can say which browser it was.
It tells Part 9 by itself: which website is open (its full domain) and which model that task uses,
and when the task is complete. It can be stopped at once (stop()): the browser closes and no action runs after it.
It counts downloads and uploads (MB) for Part 6. If Chromium is missing when a task starts, it installs it itself."""
import asyncio
import base64
import re
import subprocess
import sys
from urllib.parse import urlparse

import part6_checker as part6
import part9_progress as part9

READY = {"ok": False}
PRIVATE_WORDS = re.compile(r"login|log-in|signin|sign-in|password|passwd|otp|account|auth|verify|checkout|payment", re.I)
THUMB_WIDTH = 360


def _install_chromium() -> str:
    r = subprocess.run([sys.executable, "-m", "playwright", "install", "chromium"],
                       capture_output=True, text=True, timeout=900)
    if r.returncode != 0:
        return ((r.stderr or r.stdout) or "unknown error").strip()[-200:]
    return ""


def _report_mb(job, mb: float) -> None:
    fn = getattr(part6, "add_data_mb", None)
    if fn is None:
        print("[part4] part6 has no add_data_mb yet", flush=True)
        return
    try:
        fn(job, mb)
    except Exception as e:
        print(f"[part4] report to part6 failed: {e}", flush=True)


def host_of(url: str) -> str:
    """The full domain of a website, for example chatgpt.com (no www., no path)."""
    try:
        h = (urlparse(url).hostname or "").lower()
    except Exception:
        return ""
    return h[4:] if h.startswith("www.") else h


class Browser:
    def __init__(self, pw, browser, page, cdp, job=None):
        self.pw = pw
        self.browser = browser
        self.page = page
        self.cdp = cdp
        self.job = job
        self.slot = (job or {}).get("slot")      # the browser number (1 to 5)
        self.pending_bytes = 0
        self.last_host = ""
        self.stopped = False

    def _check(self) -> None:
        """Every action checks first: after a stop, nothing more runs in the browser."""
        if self.stopped:
            raise RuntimeError("Stopped")

    # ---- data counting (bytes) ----
    def _on_loaded(self, params: dict) -> None:
        self.pending_bytes += int(params.get("encodedDataLength") or 0)

    def _on_request(self, request) -> None:
        body = request.post_data_buffer
        if body:
            self.pending_bytes += len(body)

    def flush(self) -> None:
        if self.pending_bytes and self.job is not None:
            mb = self.pending_bytes / (1024 * 1024)
            self.pending_bytes = 0
            _report_mb(self.job, mb)

    # ---- what the panel needs ----
    def current_url(self) -> str:
        return self.page.url or ""

    def tell_site(self) -> None:
        host = host_of(self.current_url())
        if not host or host == self.last_host or self.job is None or host == "about:blank":
            return
        self.last_host = host
        part9.site(self.job, host, title="", ai=self.job.get("ai", "claude"))

    def tell_complete(self) -> None:
        if self.job is None or not self.last_host:
            return
        part9.complete(self.job, self.last_host)

    async def screenshot(self):
        try:
            title = await self.page.title()
        except Exception:
            title = ""
        if PRIVATE_WORDS.search(self.current_url()) or PRIVATE_WORDS.search(title or ""):
            return None
        try:
            raw = await self.page.screenshot(type="jpeg", quality=55, full_page=False)
            return base64.b64encode(raw).decode("ascii")
        except Exception as e:
            print(f"[part4] screenshot failed: {e}", flush=True)
            return None

    # ---- actions (what the AI asks for) ----
    async def goto(self, url):
        self._check()
        await self.page.goto(url, wait_until="domcontentloaded", timeout=30000)
        self._check()
        self.tell_site()

    async def click(self, selector):
        self._check()
        await self.page.click(selector, timeout=8000)
        self._check()
        self.tell_site()

    async def type(self, selector, text, enter=False):
        self._check()
        await self.page.fill(selector, text, timeout=8000)
        self._check()
        if enter:
            await self.page.keyboard.press("Enter")

    async def press(self, key):
        self._check()
        await self.page.keyboard.press(key)
        self._check()
        self.tell_site()

    async def evaluate(self, js):
        self._check()
        result = await self.page.evaluate(js)
        self.flush()
        return result

    async def stop(self):
        """Stops at once: marks the browser stopped and closes it. Used by Part 9 when the user presses stop."""
        self.stopped = True
        await self.close()

    async def close(self):
        self.flush()
        try:
            if self.browser:
                await self.browser.close()
        except Exception:
            pass
        finally:
            if self.pw:
                try:
                    await self.pw.stop()
                except Exception:
                    pass
            self.browser = None
            self.pw = None


async def open(job=None):
    from playwright.async_api import async_playwright
    args = ["--no-sandbox", "--disable-dev-shm-usage"]
    slot = (job or {}).get("slot")

    for attempt in range(2):
        pw = await async_playwright().start()
        browser = None
        try:
            browser = await pw.chromium.launch(headless=True, args=args)
            page = await browser.new_page(viewport={"width": THUMB_WIDTH, "height": 640})
            cdp = await page.context.new_cdp_session(page)
            await cdp.send("Network.enable")
            b = Browser(pw, browser, page, cdp, job)
            cdp.on("Network.loadingFinished", b._on_loaded)
            page.on("request", b._on_request)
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
                err = await asyncio.to_thread(_install_chromium)
                if err:
                    raise RuntimeError(f"Browser {slot}: Chromium install failed: {err}") from e
                continue
            raise RuntimeError(f"Browser {slot} could not start: {str(e)[:200]}") from e
