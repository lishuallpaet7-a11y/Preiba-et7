num1=int(input('Ingrese el primer numero'))
num2=int(input('Ingrese el segundo numero'))
if (num1>num2):
    num1=num2
    print (f'Numeros pares en {num1} y {num2}:')
for i in range (num1, num2 + 1):
        if(i%2==0):
            print (f'{i}p')
print (f'Numeros pares en {num1} y {num2}:')        
for i in range (num1, num2 + 1):    
        if (i%2!=0):
            print (f'{i}i')

