
numeros = []
print('Ingresa números mayores a 0:')
num = int(input('Número: ')) 
while num != 0:
    if num < 0:
        print('Solo se permiten números mayores a 0.')
    elif num in numeros:
        print('El número ya fue ingresado. Por favor, intenta con otro.')
    else:
        numeros.append(num)
    num = int(input('Número: '))  
print('Números ingresados:')
for i in numeros:
    print(i)


     
         