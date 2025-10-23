import subprocess, sys
from pathlib import Path

def test_cli_runs(tmp_path):
    # cria CSV temporário
    csv = tmp_path / 'vendas.csv'
    csv.write_text('produto,preco_unitario,quantidade\nCamiseta,49.9,2\nCalca,99.9,1\n')
    result = subprocess.run([sys.executable, '-m', 'vendas_cli.cli', str(csv), '--format', 'text'], capture_output=True, text=True)
    assert 'Relatório de Vendas' in result.stdout
