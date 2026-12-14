import random
matriz=[[1,2,3],[4,5,6],[7,8,9]]
for linha in matriz:
    print(f'esté e o primeiro termo da linha: {linha[0]}')
    for elemento in linha:
        elemento_aleatorio = random.choice(linha)
        print(f'valor aleatório da linha: {elemento_aleatorio}')