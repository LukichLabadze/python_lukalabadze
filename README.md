# Python Luka Labadze - Homework Project

This repository contains two Python exercises:  

1. **Exercise 1** — Combat Units Simulation  
2. **Exercise 2** — Florist API (FastAPI)

---

## **Project Structure**

python_lukalabadze/
│
├─ exercise1/ # Combat Units
│ ├─ src/
│ │ ├─ combat_unit.py
│ │ ├─ commander.py
│ │ ├─ group.py
│ │ ├─ spy.py
│ │ ├─ warrior.py
│ │ └─ wizard.py
│ └─ main.py # Entry point for exercise 1
│
├─ exercise2/ # FastAPI Florist
│ ├─ app/
│ │ ├─ main.py
│ │ ├─ models.py
│ │ ├─ schemas.py
│ │ ├─ services.py
│ │ └─ storage.py
│ ├─ data/ # JSON storage files
│ │ ├─ flowers.json
│ │ └─ invoices.json
│ └─ tests/ # Pytest tests
│ ├─ test_models.py
│ └─ test_services.py
│
├─ .gitignore
├─ requirements.txt # Python dependencies
└─ README.md

## **Requirements**

- Python 3.13+
- Packages (can be installed via `requirements.txt`):

fastapi==0.129.0
uvicorn==0.21.1
pydantic==1.10.7
pytest==9.0.2

Install packages:

```bash
pip install -r requirements.txt

cd exercise1
python main.py

main.py creates units (Warrior, Wizard, Spy) and a group, moves them, and prints output.

cd exercise2
python -m uvicorn app.main:app --reload

Endpoints

/flowers — Create, read, update, delete flowers

/invoices — Manage invoices

/loyalty/{customer_name} — Check customer loyalty status

cd exercise2
pytest