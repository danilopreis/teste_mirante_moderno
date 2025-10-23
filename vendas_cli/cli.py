from __future__ import annotations
import logging
import sys
from vendas_cli.parser import build_arg_parser, parse_dates
from vendas_cli.core import read_sales, filter_by_date, total_by_product, total_all_sales, best_selling_product
from vendas_cli.output import format_text, format_json

logging.basicConfig(level=logging.INFO, format='%(levelname)s: %(message)s')
logger = logging.getLogger('vendas-cli')

def main(argv: list[str] | None = None) -> int:
    parser = build_arg_parser()
    args = parser.parse_args(argv)
    if args.verbose:
        logger.setLevel(logging.DEBUG)
        logger.debug('Modo verbose ativado')

    try:
        start, end = parse_dates(args.start, args.end)
    except Exception as e:
        logger.error('Datas inválidas: %s', e)
        return 2

    logger.info('Lendo arquivo %s', args.path)
    try:
        sales = read_sales(args.path, delimiter=args.delimiter)
    except Exception as e:
        logger.error('Falha ao ler vendas: %s', e)
        return 3

    original_count = len(sales)
    logger.info('Vendas lidas: %d', original_count)

    sales = filter_by_date(sales, start, end)
    filtered_count = len(sales)
    logger.info('Vendas após filtro (se aplicado): %d', filtered_count)

    totals = total_by_product(sales)
    total_all = total_all_sales(sales)
    best = best_selling_product(sales)

    if args.format == 'json':
        out = format_json(totals, total_all, best)
    else:
        out = format_text(totals, total_all, best)

    if args.output:
        with open(args.output, 'w', encoding='utf-8') as fh:
            fh.write(out)
        logger.info('Relatório salvo em %s', args.output)
    else:
        print(out)
    return 0

if __name__ == '__main__':
    raise SystemExit(main())
