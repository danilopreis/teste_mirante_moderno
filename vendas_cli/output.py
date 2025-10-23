from __future__ import annotations
import json
from typing import Dict, Optional, List
from vendas_cli.core import Sale

def format_text(totals: Dict[str, float], total_all: float, best: Optional[dict]) -> str:
    lines: List[str] = []
    lines.append("Relatório de Vendas\n")
    lines.append(f"{'Produto':32} | {'Valor':>10}")
    lines.append("-" * 46)
    for prod, val in sorted(totals.items(), key=lambda kv: kv[1], reverse=True):
        lines.append(f"{prod:32} | {val:10.2f}")
    lines.append("\n")
    lines.append(f"Valor total: {total_all:.2f}")
    if best:
        lines.append(f"Produto mais vendido: {best['product']} (quantidade: {best['quantity']})")
    return "\n".join(lines)

def format_json(totals: Dict[str, float], total_all: float, best: Optional[dict]) -> str:
    payload = {'totals': totals, 'total_all': total_all, 'best_selling': best}
    return json.dumps(payload, ensure_ascii=False, indent=2)
