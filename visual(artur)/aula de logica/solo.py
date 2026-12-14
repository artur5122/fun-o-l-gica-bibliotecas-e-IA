import pyautogui as pn
import time
import pandas as pd

link='https://dlp.hashtagtreinamentos.com/python/intensivao/login'
pn.PAUSE=1.5
#abrir o navegador

pn.press('win')
pn.write('edge')
pn.press('enter')
time.sleep(1)

#entrar no site
pn.write(link)
pn.press('enter')
time.sleep(1)

#logar no site
pn.click(x=596, y=504)
pn.write("artur")
pn.press("tab")
pn.write("123456")
pn.press("tab")
pn.press("enter")
time.sleep(3)
#colocar os itens da tabela no site

tabela = pd.read_csv("produtos.csv")


for linha in tabela.index:
    pn.click(x=613, y=353)
    #codigo
    codigo=tabela.loc[linha,"codigo"]
    pn.write(codigo)
    pn.press("tab")

    #marca
    marca=tabela.loc[linha,"marca"] 
    pn.write(marca)
    pn.press("tab")

    #tipo
    tipo=tabela.loc[linha,"tipo"]
    pn.write(tipo)
    pn.press("tab")

    #categoria
    categoria = str(tabela.loc[linha,"categoria"])
    pn.write(categoria)
    pn.press("tab")
    #preco unitario
    preço=str(tabela.loc[linha,"preco_unitario"])
    pn.write(preço)
    pn.press("tab")
    #custo
    custo=str(tabela.loc[linha,"custo"])
    pn.write(custo)
    pn.press("tab")
    #obs
    obs=str(tabela.loc[linha,"obs"])
    pn.write(obs)
    pn.press("tab")
    pn.press("enter")
    pn.scroll(5000)
  