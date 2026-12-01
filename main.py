
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(
    title="Quiz Sprint Browser",
    version="1.0.0"
)

# Allow website requests
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
async def home():
    return {
        "status": "success",
        "message": "Website is running successfully!"
    }

@app.get("/health")
async def health():
    return {
        "status": "healthy"
    }
