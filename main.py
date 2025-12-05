import requests
from utils import converter

def main():
    print("=== Conversor de Moedas ===")
    valor = float(input("Valor em BRL: "))
    moeda = input("Converter para (USD/EUR): ").upper()

    try:
        resultado = converter(valor, moeda)
        print(f"{valor} BRL = {resultado:.2f} {moeda}")
    except Exception as e:
        print("Erro:", e)

if __name__ == "__main__":
    main()
