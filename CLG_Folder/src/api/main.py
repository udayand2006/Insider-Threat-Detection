from fastapi import FastAPI
from .ueba import router as ueba_router

# Create FastAPI app instance (THIS WAS MISSING)
app = FastAPI(
    title="UEBA-based Insider Threat & PAM System",
    description="Academic project for Insider Threat Detection using UEBA",
    version="1.0"
)

# Register UEBA routes
app.include_router(ueba_router, prefix="/ueba", tags=["UEBA"])


@app.get("/")
def root():
    return {
        "status": "running",
        "message": "UEBA + PAM Insider Threat Detection API"
    }
