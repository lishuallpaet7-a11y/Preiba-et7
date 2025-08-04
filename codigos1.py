codigo='PP999'
print('Ingrese codigos')
auxcodigos=input() 
for i in range(len(auxcodigos)):
    if auxcodigos[0]=='A' and auxcodigos[1]=='R':
        print('Pais de origen: Argentina')
    elif auxcodigos[0]=='B' and auxcodigos[1]=='R':
        print('Pais de origen: Brasil')
    elif auxcodigos[0]=='C' and auxcodigos[1]=='L':
        print('Pais de origen: Chile')  
    elif auxcodigos[0]=='U' and auxcodigos[1]=='S':
        print('Pais de origen: Estados Unidos')

codigo='999'
print('Ingrese numero de lote')
auxlote=input()
numeros=['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
n1=0
n2=0
n3=0
for i in range(len(auxlote)):
    if codigo[0] == numeros[i]:
        n1 = i
    if codigo[1] == numeros[i]:
        n2 = i 
    if codigo[2] == numeros[i]:    
        n3 = i
lote=n1*100 + n2*10 + n3
for i in range(len(auxlote)):
    if i ==0 and lote >=111 and lote <= 999:
        print('Lote correcto') 