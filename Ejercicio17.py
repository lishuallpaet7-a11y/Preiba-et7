numeros = []
num = -1
while num != 0:
    num = int(input("Ingresá un número mayor a 0 (0 para salir): "))
    if num > 0:
        numeros.insert (len (numeros), num)
    elif num < 0:
        print("Número inválido. Debe ser mayor a 0 o 0 para salir.")
suma = 0
pares = 0
impares = 0
i = 0
while i < len(numeros):
    suma= suma + numeros[i]
    if numeros[i] % 2 == 0:
        pares += 1
    else:
        impares += 1
    i += 1
if len(numeros) > 0:
    promedio = suma / len(numeros)
else:
    promedio = 0
print("Números ingresados:", num)
print("Sumatoria:", suma)
print("Promedio:", promedio)
print("Cantidad de pares:", pares)
print("Cantidad de impares:", impares)

