from __future__ import annotations
import logging
from dataclasses import dataclass
from datetime import datetime
from typing import List, Optional, Tuple, Dict
import pandas as pd

logger = logging.getLogger(__name__)

@dataclass
class Sale:
    product: str
    price: float
    quantity: int
    date: Optional[datetime] = None

def read_sales(path: str, delimiter: str = ',', encoding: str = 'utf-8') -> List[Sale]:
    """Lê o CSV usando pandas e retorna uma lista de Sales.
    Aceita nomes de coluna em português e inglês, e tenta normalizar tipos."""
    df = pd.read_csv(path, sep=delimiter, encoding=encoding)
    # Normalizar nomes de colunas
    columns = {c.lower(): c for c in df.columns}
    def get_col(*cands):
        for c in cands:
            key = c.lower()
            if key in columns:
                return columns[key]
        return None

    product_col = get_col('product', 'produto', 'produto_name')
    price_col = get_col('price', 'preco_unitario', 'preco', 'valor')
    qty_col = get_col('quantity', 'quantidade', 'qty')
    date_col = get_col('date', 'data')

    # Validar colunas obrigatórias
    if product_col is None or price_col is None or qty_col is None:
        missing = [name for name, col in [('product', product_col), ('price', price_col), ('quantity', qty_col)] if col is None]
        raise ValueError(f"CSV missing required columns: {missing}")

    sales: List[Sale] = []
    for _, row in df.iterrows():
        try:
            product = str(row[product_col])
            price = float(row[price_col])
            quantity = int(row[qty_col])
            date = None
            if date_col and pd.notna(row[date_col]):
                # tenta parse flexível
                date = pd.to_datetime(row[date_col], dayfirst=False, errors='coerce')
                if pd.isna(date):
                    date = pd.to_datetime(row[date_col], dayfirst=True, errors='coerce')
                if pd.isna(date):
                    date = None
                else:
                    date = date.to_pydatetime()
            sales.append(Sale(product=product, price=price, quantity=quantity, date=date))
        except Exception as e:
            logger.warning("Ignorando linha inválida: %s — %s", row.to_dict(), e)
    return sales

def filter_by_date(sales: List[Sale], start: Optional[datetime], end: Optional[datetime]) -> List[Sale]:
    if start is None and end is None:
        return sales
    result = []
    for s in sales:
        if s.date is None:
            continue
        if start and s.date < start:
            continue
        if end and s.date > end:
            continue
        result.append(s)
    return result

def total_by_product(sales: List[Sale]) -> Dict[str, float]:
    totals = {}
    for s in sales:
        totals[s.product] = totals.get(s.product, 0.0) + (s.price * s.quantity)
    return totals

def total_all_sales(sales: List[Sale]) -> float:
    return sum(s.price * s.quantity for s in sales)

def best_selling_product(sales: List[Sale]):
    qtys = {}
    for s in sales:
        qtys[s.product] = qtys.get(s.product, 0) + s.quantity
    if not qtys:
        return None
    best = max(qtys.items(), key=lambda kv: kv[1])
    return {'product': best[0], 'quantity': best[1]}
