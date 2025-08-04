
palabraingresada=(input('Ingrese una palabra'))
i = 0
if palabraingresada == " ":
    print("La palabra no puede estar en blanco")
else:
    for i in range (len(palabraingresada)):
        if palabraingresada[i] >= '0' and palabraingresada[i] <='9':
            print ('La palabra no puede tener números')
        else:
            minusculasvyl=[]
            mayusculasvyl=[]
            for i in range (len(palabraingresada)):
                if 'a'<=palabraingresada[i] and palabraingresada[i] <='z':
                    minusculasvyl.append(palabraingresada[i])
                elif 'A'<=palabraingresada[i] and palabraingresada[i] <='Z':
                    mayusculasvyl.append(palabraingresada[i])
    print ('el vector de minusculas y vocales es ', minusculasvyl)
    print ('el vector de mayusculas y vocales es ', mayusculasvyl)
    print ('la cantidad de minusculas es ', len(minusculasvyl))
    print ('la cantidad de mayusculas es ', len(mayusculasvyl))