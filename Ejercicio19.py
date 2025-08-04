lista=[]
print ('Ingrese la opcion que desee')
print('1-Ingresar numeros') 
print('2-Eliminar numeros')
print('3-Mostrar el numero mayor e impar')
print('4-mostrar el numero menor y par')
print('5-Salir')
Opcion=int(input('Ingrese la opcion'))
while (Opcion!=0):
    if Opcion==1:
        print('OPCION 1')
        NumeroIngresado = int(input('ingrrese numeros'))
        while NumeroIngresado!=0:
            if NumeroIngresado > 0:
                lista.append(NumeroIngresado)#el append añade numeros a la lista. 
                NumeroIngresado=int(input('ingrrese numeros'))
            else :
                print('debe ingresar un numero mayor a 0')     
    elif Opcion==2: 
        print ('OPCION 2') 
        NumeroIngresado= int (input('Ingrese numeros'))
        for i in range(len(lista)) :
            if lista[i]==NumeroIngresado: 
                lista.pop(i)
                print(lista) 
    elif Opcion==3: 
        print ('OPCION 3')
        mayor=0 
        for i in range (len(lista)):
            if lista[i] %2 !=0 and lista[i] > mayor:
                mayor = lista[i]
                print('El mayor e impar es', mayor)            
    elif Opcion==4: 
        print ('OPCION 4')
        menor=99999999999
        for i in range (len (lista)):
            if lista[i] %2 ==0 and lista [i] < menor:
                menor = lista [i]
                print ('El menor y par es ', menor)   
        print()                                  
    elif Opcion==5: 
        print ('OPCION 5')

    
    print ('Ingrese la opcion que desee')
    print('1-Ingresar numeros') 
    print('2-Eliminar numeros')
    print('3-Mostrar el numero mayor e impar')
    print('4-mostrar el numero menor y par')
    print('5-Salir')
    Opcion=int(input('Ingrese la opcion'))        