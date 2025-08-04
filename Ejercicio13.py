listmayor=[i*10 for i in range (1,11)]
print('lista de numeros:')
print(listmayor)
mayor=listmayor[0]
for elemento in listmayor:    
    if elemento > mayor:
        mayor=elemento
print('El elemento mayor es ',mayor)
