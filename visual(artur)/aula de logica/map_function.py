#função map
#usa uma função e um parametro

salarios = [1000, 5000, 400, 1250]

def aumentar_salario(salarios):
    if salarios > 3000:
        novo_salario = salarios * 1.08
    else:
        novo_salario = salarios * 1.1
    return novo_salario
novos_salarios = list(map(aumentar_salario, salarios))
print(novos_salarios)