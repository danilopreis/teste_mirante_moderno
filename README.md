vendas-cli-turbo
=================

Versão turbinada do vendas-cli, usando pandas.

Instalação (recomenda-se criar um venv):
    pip install -r requirements.txt
    pip install .

Uso:
    vendas-cli path/to/vendas.csv --format text
    vendas-cli path/to/vendas.csv --format json --start 2025-01-01 --end 2025-03-31 --delimiter ";" --output rel.json --verbose

