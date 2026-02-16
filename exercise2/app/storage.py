from __future__ import annotations
import json
from pathlib import Path
from typing import Any, Dict, List, Optional

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
FLOWERS_FILE = DATA_DIR / "flowers.json"
INVOICES_FILE = DATA_DIR / "invoices.json"

def ensure_db_files():
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    if not FLOWERS_FILE.exists():
        FLOWERS_FILE.write_text("[]", encoding="utf-8")
    if not INVOICES_FILE.exists():
        INVOICES_FILE.write_text("[]", encoding="utf-8")

def _load_list(path: Path) -> List[Dict[str, Any]]:
    ensure_db_files()
    return json.loads(path.read_text(encoding="utf-8"))

def _save_list(path: Path, items: List[Dict[str, Any]]):
    ensure_db_files()
    path.write_text(json.dumps(items, ensure_ascii=False, indent=2), encoding="utf-8")

def load_flowers() -> List[Dict[str, Any]]:
    return _load_list(FLOWERS_FILE)

def save_flowers(items: List[Dict[str, Any]]):
    _save_list(FLOWERS_FILE, items)

def load_invoices() -> List[Dict[str, Any]]:
    return _load_list(INVOICES_FILE)

def save_invoices(items: List[Dict[str, Any]]):
    _save_list(INVOICES_FILE, items)

def find_by_id(items: List[Dict[str, Any]], item_id: str) -> Optional[Dict[str, Any]]:
    return next((x for x in items if x.get("id") == item_id), None)