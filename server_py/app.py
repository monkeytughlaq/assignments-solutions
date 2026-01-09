from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from datetime import datetime
import os
import logging
from server_py.routes import instrument_routes, order_routes, trade_routes, portfolio_routes

app = FastAPI(title="Trading SDK API")

# Enable CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

logging.basicConfig(level=logging.INFO, 
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

@app.get("/health")
async def health_check():
    return {"status": "ok", "timestamp": datetime.now().isoformat()}


# API Routes
app.include_router(instrument_routes.router, prefix="/api/v1/instruments", tags=["instruments"])
app.include_router(order_routes.router, prefix="/api/v1/orders", tags=["orders"])
app.include_router(trade_routes.router, prefix="/api/v1/trades", tags=["trades"])
app.include_router(portfolio_routes.router, prefix="/api/v1/portfolio", tags=["portfolio"])

# Serve static frontend files
client_build_path = os.path.join(os.path.dirname(__file__), "../client/dist")
if os.path.exists(client_build_path):
    app.mount("/assets", StaticFiles(directory=os.path.join(client_build_path, "assets")), name="assets")
    
    # Catch-all route to serve index.html for React routing
    @app.get("/{full_path:path}")
    async def serve_react_app(full_path: str):
        # Don't catch API routes
        if full_path.startswith("api/"):
            return {"error": "Not found"}
        
        index_path = os.path.join(client_build_path, "index.html")
        if os.path.exists(index_path):
            return FileResponse(index_path)
        return {"error": "Frontend not built"}
