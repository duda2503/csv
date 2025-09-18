import csv
arquivo_csv= open("dados.csv")
leitor = csv.DictReader(arquivo_csv )


for linha in leitor:
    leitor = csv.DictReader(arquivo_csv )   
    if linha["Marca"] == "Ford":
          print(linha)


for linha in leitor:
    preço = int(linha["preço"])
    if preço < 50000:
         print(linha)