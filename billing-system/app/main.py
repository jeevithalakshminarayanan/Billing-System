from fastapi import FastAPI, Request
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(
    title="Billing System",
    description="A FastAPI-based billing system with product management and invoice generation",
    version="1.0.0"
)

# CORS Middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Mount static files
app.mount("/static", StaticFiles(directory="static"), name="static")

# Templates
templates = Jinja2Templates(directory="templates")

# Import routers after app creation
from app.api.endpoints import products, bills, history

# Include routers
app.include_router(products.router, prefix="/api/products", tags=["products"])
app.include_router(bills.router, prefix="/api/bills", tags=["bills"])
app.include_router(history.router, prefix="/api/history", tags=["history"])

@app.get("/")
async def home(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})