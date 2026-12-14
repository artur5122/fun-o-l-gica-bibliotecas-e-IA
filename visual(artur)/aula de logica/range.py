import time 

lista = list(range(5)) #tem 5 numeros começa do 0 até o 4
print(lista)

lista2 = list(range(1,6))# vai de 1 a 5
print(lista2)

#adicioando um step
lista3 =list(range(1,10,2))
print(lista3)#soma 2 e conta

#contagem de traz para frente
lista4=list(range(5,0,-1))
print(lista4)

for i in range(5 , 0 , -1):
    print(i, end="\r")
    time.sleep(1)