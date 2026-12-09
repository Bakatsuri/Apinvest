import sys
from pathlib import Path

root = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(root))

from app.integrations.bacen import buscar_cotacao

dados = buscar_cotacao("USD", "2026-12-07")
if dados is not None:
    for cotacao in dados["cotacoes"]:
        print("Tipo:", cotacao["tipo_boletim"])
        print("Compra:", cotacao["cotacao_compra"])
        print("Venda:", cotacao["cotacao_venda"])
        print("Data:", cotacao["data_hora_cotacao"])
        print("--------------------")
