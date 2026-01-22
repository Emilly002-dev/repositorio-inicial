#importar bibliotecas
import pandas as pd
import time 
import pyautogui

#abrir navegador 
pyautogui.press ('win')
time.sleep (0.5)
pyautogui.write ('navegador opera gx')
pyautogui.press ('enter')
time.sleep (0.5)
#cadastrando no site
pyautogui.write ('https://dlp.hashtagtreinamentos.com/python/intensivao/login')
pyautogui.press ('enter')
time.sleep (2)
pyautogui.click (x=441, y=390)
pyautogui.write ('umemail@gmail.com')
pyautogui.press ('tab')
pyautogui.write ('senha')
pyautogui.click (x=693, y=557)
time.sleep (2)


#importando produtos na tabela 
tabela = pd.read_csv (r'c:\Users\win\Downloads\produtos.csv')

print (tabela)

#incluindo produtos 
for linha in tabela.index:
    pyautogui.click (x=411, y=284)
    pyautogui.write (str(tabela.loc[linha, 'codigo']))
    pyautogui.press ('tab')
    pyautogui.write (str(tabela.loc[linha, 'marca']))
    pyautogui.press ('tab')
    pyautogui.write (str(tabela.loc[linha, 'tipo']))
    pyautogui.press ('tab')
    pyautogui.write (str(tabela.loc[linha, 'categoria']))
    pyautogui.press ('tab')
    pyautogui.write (str(tabela.loc[linha, 'preco_unitario']))
    pyautogui.press ('tab')
    pyautogui.write (str(tabela.loc[linha, 'custo']))
    pyautogui.press ('tab')
    obs = tabela.loc [linha, 'obs']
    if pd.isna('obs'):
        pyautogui.write (str(tabela.loc[linha, 'obs']))
    pyautogui.press ('tab')
    pyautogui.press ('enter')

    pyautogui.scroll (5000)
    time.sleep (0.5)