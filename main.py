from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import os

app = FastAPI(
    title="Quiz Sprint Browser",
    version="1.0.1"
)

# CORS Configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Home Route
@app.get("/")
async def home():
    return {
        "status": "success",
        "message": "Quiz Sprint Browser is running!",
        "server": "Render",
        "playwright": "Ready for browser initialization"
    }

# Health Check
@app.get("/health")
async def health():
    return {
        "status": "healthy",
        "port": os.environ.get("PORT", "not set")
    }

# Browser Status
@app.get("/browser-status")
async def browser_status():
    try:
        from playwright.async_api import async_playwright

        async with async_playwright() as p:
            browser = await p.chromium.launch(
                headless=True,
                args=[
                    "--no-sandbox",
                    "--disable-dev-shm-usage"
                ]
            )
            await browser.close()

        return {
            "status": "success",
            "message": "Chromium browser is working!"
        }

    except Exception as e:
        return {
            "status": "error",
            "message": str(e)
        }
