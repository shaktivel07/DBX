from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from fastapi.staticfiles import StaticFiles
from server.routes import schema, query, permissions, diff, nl_sql, seed, audit, health
from server.middleware import setup_cors
import os

app = FastAPI(title="DBX API")

# Setup CORS
setup_cors(app)

@app.middleware("http")
async def add_debug_logging(request: Request, call_next):
    try:
        return await call_next(request)
    except Exception as e:
        return JSONResponse(
            status_code=500,
            content={"error": str(e), "message": "Backend Error"}
        )

# API Routes
app.include_router(schema.router, prefix="/api/schema")
app.include_router(query.router, prefix="/api/query")
app.include_router(permissions.router, prefix="/api/permissions")
app.include_router(diff.router, prefix="/api/diff")
app.include_router(nl_sql.router, prefix="/api/nl-sql")
app.include_router(seed.router, prefix="/api/seed")
app.include_router(audit.router, prefix="/api/audit")
app.include_router(health.router, prefix="/api/health")

# Serve Frontend
ui_path = "ui/dist"
if os.path.exists(ui_path):
    app.mount("/", StaticFiles(directory=ui_path, html=True), name="ui")
else:
    @app.get("/")
    async def root():
        return {"message": "API is running. UI not built. Run 'cd ui && npm install && npm run build' to serve the frontend."}
