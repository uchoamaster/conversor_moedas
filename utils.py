import requests

def converter(valor, moeda):
    url = "https://api.exchangerate-api.com/v4/latest/BRL"
    r = requests.get(url)
    dados = r.json()

    if moeda not in dados["rates"]:
        raise ValueError("Moeda inválida.")

    return valor * dados["rates"][moeda]
