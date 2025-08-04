listsum=[12,11,45,23,56,87,2,72,86,9,34,93]
cantidad=0
for i in range (len(listsum)): 
    if listsum[i]%2!=0:  
        cantidad+=1
        print('Numeros impares: ',listsum[i])
        print('canntidad de numeros impares', cantidad)
