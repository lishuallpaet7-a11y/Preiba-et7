numero=int(input('ingrese un numero entre 1 y 10'))
if (numero>=1)and (numero<=10):
    print(f'Tabla de multiplicacion del {numero}:')
    for i in range (11):
        print(f'{numero} x {i} = {numero*i}')
else:
    print('Numero ingresado no correspondiente')
            

    

    

