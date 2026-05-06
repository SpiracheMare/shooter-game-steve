suma = 0
with open('inventar.txt', 'r') as file:
    for line in file.readlines():
        lista = line.split(",")
        suma = suma+int(lista[1])
        if int(lista[1]) <10:
            print("Obiectul este:", lista[0])
print('Stockul este:', suma)