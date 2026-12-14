matriz=[[1,2,3],[4,5,6],[7,8,9]]
for linha in matriz:
    print(f'esté e o primeiro termo da linha: {linha[0]}')
    for matriz in linha[1:]:
        print(f'valor da matriz: {matriz}')
#o laço for percorre a matriz linha por linha
#o segundo for percorre os elementos de cada linha, exceto o primeiro
#em resumo o primeiro for é usado para o primeiro indice da lista. Já o segundo é usado para o resto da lista