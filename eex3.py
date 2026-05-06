lista_rezultata = []
with open("clients.txt", "r") as file:
    for line in file.readlines():
        lista = line.split(",")
        if lista[0][0] == "A":
            lista_rezultata.append(lista[0])
print(lista_rezultata)