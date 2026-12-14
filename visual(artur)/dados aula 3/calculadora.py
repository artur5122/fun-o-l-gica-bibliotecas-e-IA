def adicionar():
    resultado = x + y
    return resultado
def subtrair():
    resultado = x - y
    return resultado
def multiplicar():
    resultado = x * y
    return resultado
def dividir():
    if operacao!=0:
        resultado=x/y
    else:
        print('não é possivel dividir por zero')



x=int(input("digite o primeiro numero: "))
y=int(input("digite o segundo numero: "))
operacao = input("digite a operação (+, -, *): ")
if operacao == '+':
    print(adicionar())

elif operacao == '-':
    print(subtrair())

elif operacao == '*':
    print(multiplicar())

elif operacao=='/':
    print(dividir())

else:
    print('não temos esta operacação')