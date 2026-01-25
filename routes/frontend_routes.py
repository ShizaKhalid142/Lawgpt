"""
Frontend routes for serving static pages.
"""
from fastapi import APIRouter
from fastapi.responses import Response
from config import config

# Create router
router = APIRouter(tags=["Frontend"])


@router.get("/", summary="Serve main HTML page")
async def read_root():
    """
    Serve the main HTML page.
    
    Returns:
        HTML content of the main page
    """
    html_path = config.STATIC_DIR / "index.html"
    with open(html_path, "r", encoding="utf-8") as f:
        html_content = f.read()
    return Response(content=html_content, media_type="text/html")
