nombres = []

for i in range(5):
    nombre = input(f"Nombre {i + 1}: ")
    nombres.append(nombre)

letras = {}
for nombre in nombres:
    letras[nombre] = len(nombre)

print("Lista:", nombres)
print("Diccionario:", letras)