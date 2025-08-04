auxpalabra=''
palabra='cabeza'
for i in range (len(palabra)):
    if palabra[i]>='a' and palabra[i]<='z':
        auxcodigoascii=ord(palabra[i])
        auxpalabra=auxpalabra+chr(auxcodigoascii-32)
print(auxpalabra)
print(auxcodigoascii)