from __future__ import annotations
from dataclasses import dataclass, field
from datetime import date
from typing import List, Literal

VAT_RATE = 0.20

class ValidationError(Exception):
    """Raised when a business rule is violated."""
    pass

def money_round(x: float) -> float:
    return round(x + 1e-9, 2)

def ends_with_99(amount: float) -> bool:
    cents = round(amount * 100)
    return cents % 100 == 99

@dataclass(frozen=True)
class Flower:
    species: str
    id: str
    cutting_date: date
    quality: str
    price: float

    def __post_init__(self):
        if self.price <= 0:
            raise ValidationError("Flower price must be positive.")
        if not ends_with_99(self.price):
            raise ValidationError("Flower price must end with .99 (e.g. 1.99, 4.99).")

@dataclass(frozen=True)
class Invoice:
    customer_name: str
    id: str
    sales_date: date
    bouquet_flower_ids: List[str]
    sales_price: float

    @staticmethod
    def compute_sales_price(flowers: List[Flower]) -> float:
        subtotal = sum(f.price for f in flowers)
        total = subtotal * (1.0 + VAT_RATE)
        return money_round(total)

LoyaltyLevel = Literal["Bronze", "Silver", "Gold"]

@dataclass
class LoyaltyCard:
    customer_name: str
    invoices: List[Invoice] = field(default_factory=list)
    loyalty_level: LoyaltyLevel = "Bronze"

    def add_invoice(self, invoice: Invoice) -> None:
        if invoice.customer_name != self.customer_name:
            raise ValidationError("Invoices on a loyalty card must belong to the card's customer.")
        self.invoices.append(invoice)
        self.calculate_loyalty_level()

    def reset_invoice_history(self) -> None:
        self.invoices.clear()
        self.loyalty_level = "Bronze"

    def total_spent(self) -> float:
        return money_round(sum(inv.sales_price for inv in self.invoices))

    def calculate_loyalty_level(self) -> LoyaltyLevel:
        total = self.total_spent()
        if total < 200:
            self.loyalty_level = "Bronze"
        elif total < 500:
            self.loyalty_level = "Silver"
        else:
            self.loyalty_level = "Gold"
        return self.loyalty_level

    def invoices_between(self, start: date, end: date) -> List[Invoice]:
        if start > end:
            raise ValidationError("Start date must be <= end date.")
        return [inv for inv in self.invoices if start <= inv.sales_date <= end]