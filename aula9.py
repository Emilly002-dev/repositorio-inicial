#desafio 46
import time 
print ('**********')
print ('Contagem regressiva para o ano novo')
for n in range (10, -1, -1):
    time.sleep(1)
    print (n)
print ('\033[5mHappy new year!!\033[m') 
print ('**********')  
print ('----------=-----------')
#desafio 47
print ('Numeros pares')

for i in range (2, 51, 2):
    print (i ,end=' ')
print ('Fim')
print ('----------=-----------')
#desafio 48
for i in range (1, 501, 2):
   if i %3 ==0:
      print (i, end= ' ')
print ('Fim')      
print ('----------=-----------')    
#desafio 49
num = int (input('Digite um numero: '))

for i in range (1, 11):
    print (f'{i} x {num} = {i * num}')
print ('----------=-----------') 
#desafio 50    
soma = 0
cont = 0

for n in range (1, 7): 
    num = int (input('Digite um numero: ')) 
    if num %2 ==0:
        soma += num
        cont += 1     
print (f'Você mostrou {cont} numeros pares e a soma entre eles é {soma}')
print ('----------=-----------') 
#desafio 51
primeiro = int (input('Primeiro termo: '))
razao = int (input('Razão: '))
decimo = primeiro + (10 - 1) * razao

for i in range (primeiro, decimo, razao):
    print (i, end= '-')
print ('Fim')
print ('----------=-----------') 
#desafio 52
num = int (input('Digite um numero: '))
for i in range(1, num +1): 
    if num % i ==0: 
        print (f'\033[32m{i}') 
    else: 
        print (f'\033[m{i}')
print ('----------=-----------') 
#desafio 53       
frase = input ('Digite uma frase: ').lower()
frase_invertida = frase[::-1]
print (frase_invertida.lower())

if frase == frase_invertida:
    print ('É um PALINDROMO')
else:
    print ('Não é um PALINDROMO')
print ('----------=-----------') 
#desafio 54
from datetime import date

ano_atual = date.today().year
maior = 0
menor = 0
for i in range (1,8):
    ano_nascimento = int (input(f'Pessoa {i}- Em que ano você nasceu? '))
    idade_atual = ano_atual - ano_nascimento
    if idade_atual >= 21:
        maior += 1
    else:
        menor += 1

print (f'Ao todo tivemos {maior} pessoas maiores de idade e {menor} pessoas menores de idade')   
print ('----------=-----------') 
#desafio 55
menor = 0
maior = 0
for i in range (1,6):
    peso = float(input(f'{i}- Qual o seu peso atual: ')) 

    if i == 1:
        maior = peso
        menor = peso
    else:
        if peso > maior:
            maior = peso
        if peso < menor:
           menor = peso
print (f'O menor peso foi {menor}kg e o maior peso foi {maior}kg')
print ('----------=-----------') 
#desafio 56
soma = 0
maioridade = 0
homemvelho = 0
soma_mulher = 0
novas = 0

for i in range (1,5):
    nome = input(f'Pessoa[{i}]: Qual o seu nome?')
    idade = int(input(f'Pessoa[{i}]: Qual a sua idade? '))
    genero = input (f'Pessoa[{i}]: Qual o seu genero [M/F]? ').lower()
    
    soma += idade 

    if i == 1 and genero in 'Mm':
        maioridade = idade
        homemvelho = nome
    else:
        if genero in 'Mm' and idade > maioridade:
            maioridade = idade
            homemvelho = nome
    if genero in 'Ff' and idade <= 20:
        soma_mulher += 1

valor = soma / 4

print (f'A media de idade entre as pessoas é {valor}')
print (f'O Homem mais velhor se chama {homemvelho} e tem {maioridade} de idade')
print (f'Ao todo são {soma_mulher} mulher com menos de 20 anos')