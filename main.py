import os

import fastapi
from azure.monitor.opentelemetry import configure_azure_monitor

if os.getenv("APPLICATIONINSIGHTS_CONNECTION_STRING"):
    configure_azure_monitor()

app = fastapi.FastAPI(title="Projekt Zaliczeniowy DevOps")

PRODUCTS = [
    {"id": 1, "name": "Klawiatura mechaniczna", "price": 299.0},
    {"id": 2, "name": "Mysz bezprzewodowa", "price": 149.0},
]


@app.get("/")
def read_root():
    secret_status = "configured" if os.getenv("APP_SECRET_KEY") else "missing"
    return {
        "status": "ok",
        "environment": os.getenv("APP_ENV", "local"),
        "secret_status": secret_status,
    }


@app.get("/products")
def get_products():
    return {"products": PRODUCTS, "count": len(PRODUCTS)}
