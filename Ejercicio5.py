print('Ingrese la opción deseada')
print ('1-Suma')
print ('2-Resta')
print ('3-Multiplicar') 
print ('4-Dividir')
operacion=int(input())
if operacion==0:
    print('El progama se acabo')
if operacion==1:
    numero_1=int(input('ingrese su primer numero'))  
    numero_2=int(input('ingrese su segundo mumero'))
    print(f'el resultado de la suma es:{numero_1+numero_2}')
if operacion==2:
    numero_1=int(input('ingrese su primer numero'))  
    numero_2=int(input('ingrese su segundo mumero'))
    print(f'el resultado de la resta es:{numero_1-numero_2}')
if operacion==3:
    numero_1=int(input('ingrese su primer numero'))  
    numero_2=int(input('ingrese su segundo mumero'))
    print(f'el resultado de la multiplicacion es:{numero_1*numero_2}') 
elif operacion==3:
    if numero_2==0:
        print('No se puede multiplicar 0')
if operacion==4:
    numero_1=int(input('ingrese su primer numero'))  
    numero_2=int(input('ingrese su segundo mumero'))
    print(f'el resultado de la division es:{numero_1/numero_2}')
elif operacion==4:
    if numero_2==0:
        print('No se puede dividir 0')    