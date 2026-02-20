import uvicorn
import os
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse

from FastAPI.config import settings
from FastAPI.endpoints import router as api_router

app = FastAPI(title=settings.APP_NAME)

# 1. Setup CORS 
# (Important: Keep this for local dev, though less critical when served from same domain)
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.ALLOWED_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 2. Register API routes FIRST
# This ensures /api/... calls are handled by your Python logic, not the static file server
app.include_router(api_router, prefix="/api")

@app.get("/health")
def health():
    return {"status": "alive"}

# 3. Serve React Static Files
# We mount the /assets folder specifically for JS/CSS files
if os.path.exists("static"):
    app.mount("/assets", StaticFiles(directory="static/assets"), name="static")

    # 4. Catch-All Route for the SPA
    # This must be the VERY LAST route. It tells FastAPI: 
    # "If you don't recognize the URL, let React handle it."
    @app.get("/{full_path:path}")
    async def serve_frontend(full_path: str):
        # Check if the requested path is actually a file in the static folder (like favicon.ico)
        file_path = os.path.join("static", full_path)
        if os.path.exists(file_path) and os.path.isfile(file_path):
            return FileResponse(file_path)
        
        # Otherwise, return index.html to let React Router handle the path
        return FileResponse("static/index.html")

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
