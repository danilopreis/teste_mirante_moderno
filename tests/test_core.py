import pytest
from datetime import datetime
from vendas_cli.core import Sale, total_by_product, total_all_sales, best_selling_product, filter_by_date

def make_sales():
    return [
        Sale('A', 10.0, 2, datetime(2025,1,1)),
        Sale('B', 5.0, 5, datetime(2025,1,2)),
        Sale('A', 10.0, 1, datetime(2025,1,3)),
    ]

def test_total_by_product():
    sales = make_sales()
    totals = total_by_product(sales)
    assert totals['A'] == 30.0
    assert totals['B'] == 25.0

def test_total_all_sales():
    sales = make_sales()
    assert total_all_sales(sales) == 55.0

def test_best_selling_product():
    sales = make_sales()
    best = best_selling_product(sales)
    assert best == {'product':'B','quantity':5}

def test_filter_by_date():
    sales = make_sales()
    start = datetime(2025,1,2)
    end = datetime(2025,1,3)
    filtered = filter_by_date(sales, start, end)
    assert len(filtered) == 2
    assert filtered[0].product == 'B'
