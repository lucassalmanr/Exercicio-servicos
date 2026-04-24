from menu import menu
from leitura import ler

def precos(opcao):
    dados = ler()
    if(opcao != 7):
        lista = list(dados.keys())
        sistema = (lista[opcao - 1])
        return [sistema,dados[sistema]]
    else:
        return "Volte sempre"
