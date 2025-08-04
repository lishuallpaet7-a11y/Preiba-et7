sum=0
acum=0
num1=int(input('Ingresa un numero'))
while(num1!=0):
    sum+=num1 
    acum+=1
    num1=int(input('ingresar otro numero')) 
if (acum>0):
    prom=sum/acum
    print(f'El promedio de los numeros es {prom}')
else:
    print('no se ingreso ningún numero')    


