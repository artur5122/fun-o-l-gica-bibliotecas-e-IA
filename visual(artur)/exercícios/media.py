import numpy as np

numeros = [10, 20, 30, 40, 50]
media = np.mean(numeros)





#quem gastou mais dinheiro
joao=[300,500,200,800]
pedro = [200,400,500,701]
joao_soma= sum(joao)
pedro_soma = sum(pedro)
print(f'os gastos de joao foram',joao_soma,'é os de pedro foram',pedro_soma)
if joao_soma > pedro_soma:
    print(f'joao gastou',joao_soma-pedro_soma,'a mais')
elif pedro_soma > joao_soma:
    print(f'pedro gastou',pedro_soma-joao_soma,'a mais que joao')
else:
    print('os dois gastaram igualmente')


#partir uma lista de palavras qualquer
palavras = ['Python','SQL','codigo','Web','Programação']
maior_palavra = palavras[0]
menor_palavra = palavras[0]

for palavra in palavras:
    if len(palavra) > len(maior_palavra):
        maior_palavra = palavra
    if len(palavra) < len(menor_palavra):
        menor_palavra = palavra

print('a maior palavra é ',maior_palavra)
print('a menor palavra é',menor_palavra)


#encontre o segundo maior valor
numeros = [32,10,58,30,55,12,28,51]
crescente = sorted(numeros, reverse=True)
print(crescente[1])


#detector de palindromo

palavra='arara'
palavra_invertida = palavra[::-1]

palindromo = palavra ==palavra_invertida
if palindromo==True:
    print(f'a palavra',palavra,'é um palindromo')
else:
    print('a palavra',palavra,'não é um palindromo')