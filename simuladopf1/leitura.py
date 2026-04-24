import json
def ler():
    with open ("data.json","r") as f:
        dados = json.load(f)
        return dados