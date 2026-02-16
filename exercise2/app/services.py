from __future__ import annotations
from datetime import date
from typing import List, Dict
from app.models import Flower, Invoice, ValidationError
from app import storage

# ---------- Flowers ----------
def flower_from_dict(d: dict) -> Flower:
    return Flower(
        species=d["species"],
        id=d["id"],
        cutting_date=date.fromisoformat(d["cutting_date"]),
        quality=d["quality"],
        price=float(d["price"]),
    )

def flower_to_dict(f: Flower) -> dict:
    return {
        "species": f.species,
        "id": f.id,
        "cutting_date": f.cutting_date.isoformat(),
        "quality": f.quality,
        "price": f.price,
    }

def list_flowers() -> List[Flower]:
    return [flower_from_dict(x) for x in storage.load_flowers()]

def add_flower(flower: Flower) -> Flower:
    flowers = storage.load_flowers()
    if storage.find_by_id(flowers, flower.id):
        raise ValidationError("Flower id already exists.")
    flowers.append(flower_to_dict(flower))
    storage.save_flowers(flowers)
    return flower

def update_flower(flower_id: str, new_flower: Flower) -> Flower:
    flowers = storage.load_flowers()
    existing = storage.find_by_id(flowers, flower_id)
    if not existing:
        raise ValidationError("Flower not found.")
    if new_flower.id != flower_id:
        raise ValidationError("Flower id in payload must match path id.")
    for i, x in enumerate(flowers):
        if x.get("id") == flower_id:
            flowers[i] = flower_to_dict(new_flower)
            break
    storage.save_flowers(flowers)
    return new_flower

def delete_flower(flower_id: str) -> None:
    flowers = storage.load_flowers()
    before = len(flowers)
    flowers = [x for x in flowers if x.get("id") != flower_id]
    if len(flowers) == before:
        raise ValidationError("Flower not found.")
    storage.save_flowers(flowers)

# ---------- Invoices ----------
def invoice_from_dict(d: dict) -> Invoice:
    return Invoice(
        customer_name=d["customer_name"],
        id=d["id"],
        sales_date=date.fromisoformat(d["sales_date"]),
        bouquet_flower_ids=list(d["bouquet_flower_ids"]),
        sales_price=float(d["sales_price"]),
    )

def invoice_to_dict(inv: Invoice) -> dict:
    return {
        "customer_name": inv.customer_name,
        "id": inv.id,
        "sales_date": inv.sales_date.isoformat(),
        "bouquet_flower_ids": inv.bouquet_flower_ids,
        "sales_price": inv.sales_price,
    }

def list_invoices() -> List[Invoice]:
    return [invoice_from_dict(x) for x in storage.load_invoices()]

def list_customer_invoices(customer_name: str) -> List[Invoice]:
    return [inv for inv in list_invoices() if inv.customer_name == customer_name]

def add_invoice(customer_name: str, invoice_id: str, sales_date: date, bouquet_flower_ids: List[str]) -> Invoice:
    invoices = storage.load_invoices()
    if storage.find_by_id(invoices, invoice_id):
        raise ValidationError("Invoice id already exists.")
    flowers = list_flowers()
    flower_by_id = {f.id: f for f in flowers}
    bouquet_flowers = []
    for fid in bouquet_flower_ids:
        if fid not in flower_by_id:
            raise ValidationError(f"Flower '{fid}' not available.")
        bouquet_flowers.append(flower_by_id[fid])
    if len(bouquet_flowers) == 0:
        raise ValidationError("Bouquet must contain at least one flower.")
    for f in bouquet_flowers:
        if sales_date < f.cutting_date:
            raise ValidationError("Invoice sale date cannot be prior to the flowers' cutting date.")
    sales_price = Invoice.compute_sales_price(bouquet_flowers)
    inv = Invoice(customer_name, invoice_id, sales_date, bouquet_flower_ids, sales_price)
    invoices.append(invoice_to_dict(inv))
    storage.save_invoices(invoices)
    return inv

def update_invoice(invoice_id: str, customer_name: str, sales_date: date, bouquet_flower_ids: List[str]) -> Invoice:
    invoices = storage.load_invoices()
    existing = storage.find_by_id(invoices, invoice_id)
    if not existing:
        raise ValidationError("Invoice not found.")
    flowers = list_flowers()
    flower_by_id = {f.id: f for f in flowers}
    bouquet_flowers = []
    for fid in bouquet_flower_ids:
        if fid not in flower_by_id:
            raise ValidationError(f"Flower '{fid}' not available.")
        bouquet_flowers.append(flower_by_id[fid])
    if len(bouquet_flowers) == 0:
        raise ValidationError("Bouquet must contain at least one flower.")
    for f in bouquet_flowers:
        if sales_date < f.cutting_date:
            raise ValidationError("Invoice sale date cannot be prior to the flowers' cutting date.")
    sales_price = Invoice.compute_sales_price(bouquet_flowers)
    updated = Invoice(customer_name, invoice_id, sales_date, bouquet_flower_ids, sales_price)
    for i, x in enumerate(invoices):
        if x.get("id") == invoice_id:
            invoices[i] = invoice_to_dict(updated)
            break
    storage.save_invoices(invoices)
    return updated

def delete_invoice(invoice_id: str) -> None:
    invoices = storage.load_invoices()
    before = len(invoices)
    invoices = [x for x in invoices if x.get("id") != invoice_id]
    if len(invoices) == before:
        raise ValidationError("Invoice not found.")
    storage.save_invoices(invoices)

# ---------- Search ----------
def search_flowers_by_price(min_price: float, max_price: float) -> List[Flower]:
    if min_price > max_price:
        raise ValidationError("min_price must be <= max_price")
    return [f for f in list_flowers() if min_price <= f.price <= max_price]

def search_flowers_by_cutting_date(cut_date: date) -> List[Flower]:
    return [f for f in list_flowers() if f.cutting_date == cut_date]