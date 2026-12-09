import requests

def buscar_moedas_disponiveis():
    url = "https://brasilapi.com.br/api/cambio/v1/moedas"

    response = requests.get(url, timeout=10)
    response.raise_for_status()

    return response.json()


def buscar_cotacao(moeda, data):
    moedas = buscar_moedas_disponiveis()

    codigos = [item["simbolo"] for item in moedas]

    if moeda.upper() not in codigos:
        print(f"Moeda não suportada: {moeda}")
        return None
    url = f"https://brasilapi.com.br/api/cambio/v1/cotacao/{moeda.upper()}/{data}"

    response = requests.get(url, timeout=10)
    response.raise_for_status()

    return response.json()

