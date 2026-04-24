from precos import precos
from menu import menu

opcao = 0

while opcao != 7:
    opcao = menu()
    print(precos(opcao)) 