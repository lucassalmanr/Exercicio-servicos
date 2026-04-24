from datetime import datetime
from leitura import ler



def menu():
    agora = datetime.now()
    print(agora.strftime("%Y-%m-%d %H:%M"))
    digito = 0
    dados = ler()
    lista = list(dados.keys())
    for i, y in enumerate(lista, start=1):
        print(f"{i} - {y}")

    digito = int(input("Digite a opção: ")) 
        

    return digito
    
