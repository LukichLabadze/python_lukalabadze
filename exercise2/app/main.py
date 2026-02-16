from fastapi import FastAPI, HTTPException, Query
from datetime import date
from typing import List

from app.models import Flower, LoyaltyCard, ValidationError
from app.schemas import FlowerCreate, FlowerOut, InvoiceCreate, InvoiceOut, InvoiceUpdate
from app import services

app = FastAPI(title="Florist System API")

def handle_error(e: Exception):
    if isinstance(e, ValidationError):
        raise HTTPException(status_code=400, detail=str(e))
    raise e

@app.get("/")
def root():
    return {"status": "ok", "message": "Florist API is running"}

# ---------- Flowers ----------
@app.post("/flowers", response_model=FlowerOut)
def create_flower(payload: FlowerCreate):
    try:
        flower = Flower(**payload.model_dump())
        return services.add_flower(flower)
    except Exception as e:
        handle_error(e)

@app.get("/flowers", response_model=List[FlowerOut])
def get_flowers():
    return services.list_flowers()

@app.put("/flowers/{flower_id}", response_model=FlowerOut)
def update_flower(flower_id: str, payload: FlowerCreate):
    try:
        flower = Flower(**payload.model_dump())
        return services.update_flower(flower_id, flower)
    except Exception as e:
        handle_error(e)

@app.delete("/flowers/{flower_id}")
def remove_flower(flower_id: str):
    try:
        services.delete_flower(flower_id)
        return {"status": "deleted", "id": flower_id}
    except Exception as e:
        handle_error(e)

@app.get("/flowers/search/price", response_model=List[FlowerOut])
def flowers_by_price(min_price: float = Query(..., ge=0), max_price: float = Query(..., ge=0)):
    try:
        return services.search_flowers_by_price(min_price, max_price)
    except Exception as e:
        handle_error(e)

@app.get("/flowers/search/cutting_date", response_model=List[FlowerOut])
def flowers_by_cutting_date(cutting_date: date):
    try:
        return services.search_flowers_by_cutting_date(cutting_date)
    except Exception as e:
        handle_error(e)

# ---------- Invoices ----------
@app.post("/invoices", response_model=InvoiceOut)
def create_invoice(payload: InvoiceCreate):
    try:
        inv = services.add_invoice(
            customer_name=payload.customer_name,
            invoice_id=payload.id,
            sales_date=payload.sales_date,
            bouquet_flower_ids=payload.bouquet_flower_ids,
        )
        return inv
    except Exception as e:
        handle_error(e)

@app.get("/invoices", response_model=List[InvoiceOut])
def get_invoices():
    return services.list_invoices()

@app.put("/invoices/{invoice_id}", response_model=InvoiceOut)
def update_invoice(invoice_id: str, payload: InvoiceUpdate):
    try:
        return services.update_invoice(
            invoice_id=invoice_id,
            customer_name=payload.customer_name,
            sales_date=payload.sales_date,
            bouquet_flower_ids=payload.bouquet_flower_ids,
        )
    except Exception as e:
        handle_error(e)

@app.get("/invoices/search/customer/{customer_name}", response_model=List[InvoiceOut])
def invoices_by_customer(customer_name: str):
    return services.list_customer_invoices(customer_name)

@app.delete("/invoices/{invoice_id}")
def remove_invoice(invoice_id: str):
    try:
        services.delete_invoice(invoice_id)
        return {"status": "deleted", "id": invoice_id}
    except Exception as e:
        handle_error(e)

# ---------- Loyalty ----------
@app.get("/loyalty/{customer_name}")
def loyalty_status(customer_name: str):
    invoices = services.list_customer_invoices(customer_name)
    card = LoyaltyCard(customer_name=customer_name)
    for inv in invoices:
        card.add_invoice(inv)
    return {
        "customer_name": customer_name,
        "total_spent": card.total_spent(),
        "loyalty_level": card.loyalty_level,
        "invoice_count": len(card.invoices),
    }