import pyautogui as pn
import time 
import pandas as pd

link="https://dlp.hashtagtreinamentos.com/python/intensivao/login"

pn.PAUSE=1 #tempo entre cada comando feito pelo pyautogui
pn.press('win')
pn.write('microsoft edge')
pn.press('enter')
time.sleep(2)

pn.write(link)
pn.press('enter')
time.sleep(2)

pn.click(x=611, y=502) #clica no campo email
pn.write('cleber')
pn.press('tab')
pn.write('123456')
pn.press('enter')
time.sleep(5)


tabela=pd.read_csv('produtos.csv')#lê a tabela de produtos

for linha in tabela.index: #para cada linha da tabela
    pn.click(x=613, y=353)#clica no campo de codigo
    #codigo
    codigo = tabela.loc[linha, 'codigo']#cria uma variavel que recebe os valores da linha que esta sendo olhada na coluna codigo
    pn.write(codigo)
    pn.press('tab')

    #marca
    marca = tabela.loc[linha, 'marca']#mesma coisa que a variavel codigo(isso se segue para as proximas)
    pn.write(marca)
    pn.press('tab')
    

    #tipo
    tipo = tabela.loc[linha,'tipo']
    pn.write(tipo)
    pn.press('tab')
    

    #categoria
    categoria = str(tabela.loc[linha,'categoria'])#recebe o str por se tratar de numeros(com o str transformasse em texto)
    pn.write(categoria)
    pn.press('tab')
    

    #preço
    preço = tabela.loc[linha,'preco_unitario']
    pn.write(str(preço))
    pn.press('tab')


    #custo
    custo=str(tabela.loc[linha,'custo'])
    pn.write(custo)
    pn.press('tab')


    #observação
    obs=str(tabela.loc[linha,'obs'])
    pn.write(obs)
    pn.press('tab')
    pn.press('enter')
    pn.scroll(5000)#da um scroll pra cima da tela para conseguir continuar o processo
    time.sleep(2)
