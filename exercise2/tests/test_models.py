import pytest
from datetime import date
from app.models import LoyaltyCard, Invoice, ValidationError

@pytest.fixture
def invoices():
    return [
        Invoice("Ana", "i1", date(2026, 1, 1), ["f1"], 50.00),
        Invoice("Ana", "i2", date(2026, 1, 10), ["f2"], 160.00),
        Invoice("Ana", "i3", date(2026, 2, 5), ["f3"], 400.00),
    ]

def test_add_invoice_requires_same_customer():
    card = LoyaltyCard(customer_name="Ana")
    wrong = Invoice("Nika", "x1", date(2026, 1, 2), ["f9"], 10.00)
    with pytest.raises(ValidationError):
        card.add_invoice(wrong)

def test_add_invoice_appends_and_recalculates():
    card = LoyaltyCard(customer_name="Ana")
    inv = Invoice("Ana", "i1", date(2026, 1, 1), ["f1"], 50.00)
    card.add_invoice(inv)
    assert len(card.invoices) == 1
    assert card.total_spent() == 50.00
    assert card.loyalty_level == "Bronze"

def test_reset_invoice_history():
    card = LoyaltyCard(customer_name="Ana")
    card.add_invoice(Invoice("Ana", "i1", date(2026, 1, 1), ["f1"], 50.00))
    card.add_invoice(Invoice("Ana", "i2", date(2026, 1, 10), ["f2"], 160.00))
    card.reset_invoice_history()
    assert card.invoices == []
    assert card.total_spent() == 0.00
    assert card.loyalty_level == "Bronze"

def test_calculate_loyalty_level_thresholds_bronze() -> None:
    card = LoyaltyCard(customer_name="Ana")
    card.add_invoice(Invoice("Ana", "i1", date(2026, 1, 1), ["f1"], 50.00))
    assert card.loyalty_level == "Bronze"