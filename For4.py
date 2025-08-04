numero=int
for numero in range (11):
    print(f'Tabla de multiplicar numero: {numero}')
    for i in range (11):
        print(f'{numero}x{i} = {numero*i}')
    print()