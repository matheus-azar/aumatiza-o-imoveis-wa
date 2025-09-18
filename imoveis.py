import pyautogui
import time 



#passo 1
#abrir windows
pyautogui.press('win')
#pesquisar chrome
pyautogui.write('chrome')
#abrir chrome
pyautogui.press('enter')
time.sleep(2)
#abrir kenlo
pyautogui.write('https://www.kenlo.com.br/')
time.sleep(1)
pyautogui.press('enter')
#clicar entrar 
time.sleep(3)
pyautogui.click(x=1555, y=158, button='left')

#clicar imob
time.sleep(2)
pyautogui.click(x=932, y=540, button='left')
#clicar entrar
time.sleep(2)
pyautogui.click(x=1546, y=650, button='left')


#passo 2
#clicar imoveis
time.sleep(10)
pyautogui.click(x=984, y=148, button='left')

#clicar novo imovel
time.sleep(3)
pyautogui.click(x=1004, y=210, button='left')


#clicar referencia
time.sleep(3)
pyautogui.click(x=655, y=321)
for _ in range(6):
    pyautogui.press('backspace')
    time.sleep(0.2)

#escrever codigo 

import pandas as pd

# Lê o CSV sem cabeçalho e define o nome da coluna
tabela = pd.read_csv(
    "C:/Users/Matheus/Downloads/aumatização-imoveis-wa/lista-de-imoveis(imoveis).csv",
    header=None,        # não usar a primeira linha como nome de coluna
    names=["referencia"]  # cria uma coluna chamada "referencia"
)

print("Pré-visualização do CSV:")
print(tabela.head())

# Loop nos imóveis
for linha in tabela.index:
    referencia = tabela.loc[linha, "referencia"]


    pyautogui.write(str(referencia))
    time.sleep(1)
    pyautogui.click(x=949, y=688)  # botão buscar
    time.sleep(3)


    # exemplo: editar comentário interno (se você quiser)
    pyautogui.click(x=511, y=801)  # clica no imóvel
    time.sleep(5)


    pyautogui.click(x=236, y=346) # botão editar
    time.sleep(15)


     # scroll down  
    pyautogui.scroll(-400)
    

    pyautogui.click(x=267, y=898)  # clica no campo comentário interno
    pyautogui.write("ato.")
    time.sleep(2)
   

    pyautogui.click(x=999, y=1007)  # botão salvar
    time.sleep(5)

     # clicar sim na confirmação
    pyautogui.click(x=1216, y=412)  # botão sim
    time.sleep(5)

    pyautogui.click(x=667, y=285)  # campo referência
    for _ in range(10):
        pyautogui.press("backspace")
        time.sleep(0.1)


