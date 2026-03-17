#desafio 36
v = float (input('Qual o valor da casa? '))
s = float (input('Qual o seu salário? '))
q = int (input('Quantos anos irá pagar? '))

mes = q * 12
parcela = v / mes
total = parcela * 30 /100

if total < s:
    print (f'O valor da parcela que ficou em \033[32mR${parcela :.2f}\033[m que excede 30% do seu salário, não vamos fechar acordo')
else:
   print(f'o Valor da parcela ficou em \033[32mR${parcela :.2f}\033[m podemos dar seguimento no negocio')
print ('---------=---------') 
#desafio 37  

n = int (input('Digite um numero: '))
conversao =input ('Qual será a base de conversão? 1- Binario, 2-octal, 3- hexadecimal ')

b = bin(n)[2:]
o = oct(n)[2:]
h = hex(n)[2:]

if conversao == '1':
    print (f'A conversão do numero \033[90m{n}\033[m para Binario fica {b}')
elif conversao == '2':
    print (f'A conversão do numero \033[90m{n}\033[m para Octal fica {o}')   
else:
    print (f'A conversão do numero \033[90m{n}\033[m para hexadecimal fica {h}')   
print ('--------=-------') 
#desafio 38

n1 = int (input('Digite um numero inteiro: '))  
n2 = int (input('Digite outro numero inteiro: '))

if n1 > n2:
    print (f'O numero \033[35m{n1}\033[m é maior que o numero \033[34m{n2}\033[m')
elif n1 < n2:
    print (f'O numero \033[35m{n1}\033[m é menor que o numero \033[34m{n2}\033[m')  
else:
    print(f'Os numeros \033[35m{n1}\033[m e \033[34m{n2}\033[m são iguais')
print ('-------=------')
#desafio 39

from datetime import date
ano = int (input ('Em qual ano você nasceu? '))

ano_atual = date.today().year
idade = ano_atual - ano 
falta = 18 - idade


if idade == 18:
    print ('Está na hora de se alistar')
elif idade > 18:
    print ('Passou do prazo de alistamento')
else:
    print (f'Ainda falta {falta} para se alistar, se pepare')
print ('-------=------')
#desafio 40

nota1 = float (input('Qual sua primeira nota? '))
nota2 = float (input('Qual sua segunda nota? '))

media = (nota1 + nota2)/2

if media <= 5:
    print ('\033[31;47m REPROVADO \033[m')
elif media >5.1 and media <= 6.9:
    print ('\033[33;47m RECUPERAÇÃO \033[m')
else:
    print ('\033[32;47m APROVADO \033[m')
print ('-------=------')
#desafio 41

from datetime import date
ano = int (input('Em qual ano você nasceu? '))

ano_atual = date.today ().year
idade = ano_atual - ano 

if idade <= 9:
    print ('Você está na categoria \033[4m mirim\033[m')
elif idade >= 10 and idade <= 14:
    print ('Você está na categoria \033[4m infantil\033[m')
elif idade >= 15 and idade <=19:
    print ('Você está na categoria \033[4m junior\033[m')
elif idade == 20:
    print ('você está na categoria \033[4m sênior\033[m')
else:
    print ('Você está na categoria \033[4m master\033[m')
print ('----------=--------')
#desafio 42

lado1 = float (input('Digite o primeiro angulo: '))
lado2 = float (input('Digite o segundo lado: '))
lado3 = float (input('Digite o terceiro lado: '))


if lado1 < lado2 + lado3 and lado2 < lado1 + lado3 and lado3 < lado1 + lado2:
    print ('Pode formar um triangulo ', end= '')
    if lado1 == lado2 == lado3:
        print ('Equilatero')
    elif lado1 != lado2 != lado3 != lado1:
        print ('Escaleno')   
    else:
        print ('Isóceles')
else:
   print ('Não pode formar um triangulo')
print ('-------=------')
#desafio 43

a = float (input('Qual a sua altura? '))
p = float (input('Qual o seu peso? '))

imc = p/(a * a)

if imc < 18.5:
    print ('Pelo seu imc está abaixo do peso')
elif imc >= 18.5 and imc <25:
    print ('Pelo seu imc está no peso ideal')
elif imc >= 25 and imc <= 40:
    print ('Pelo seu imc está obeso')
else:
    print ('Obesidade morbida, procure ajuda')
print ('----------=--------')
#desafio 44

preco = float (input('Qual o valor do produto? '))
print(' formas de pagamento:\n[1] CARTÃO/DINEIRO A VISTA\n[2] PARCELADO 2X\n[3] PARCELADO EM 3X OU MAIS NO CARTÃO')   
forma_pagamento = int(input('Qual a sua opcão? '))       

if forma_pagamento == 1:
    total = preco - (preco * 5/100)
    print (f'Você recebeu 5% de desconto, o valor final fica R%\033[32m{total}\033[m')
elif forma_pagamento == 2:
    parcela = preco/2
    print (f'Parcelando em 2 duas vezes o valor fica em \033[32m{parcela :.2f}\033[m')
elif forma_pagamento == 3:
    j = int (input('Em quantas vezes a parcela? '))
    juros = preco * 0.20
    total = preco + juros
    parcela = total /j
    print (f'Acima de 2x tem juros de 20% então o valor final ficou em \033[32m{parcela :.2f}\033[m')
else:
    print ('Forma de pagamento invalido')
print('-----------=--------')
#desafio 45

import random
import time
print('=-' * 11)
print ('Escolha entre:\n[1] Pedra\n[2] Papel\n[3] Tesoura ')
escolha = input ('Digite a sua opção: ')
print('=-' * 11)

time.sleep(2)

jogo = ['Pedra', 'Papel', 'Tesoura']
aleatorio = random.choice (jogo)

if escolha == '1':
    print ('Você escolheu \033[4mpedra\033[m')
elif escolha == '2':
    print ('Você escolheu \033[4mPapel\033[m')
elif escolha == '3':
    print ('Você escolheu \033[4mTesoura\033[m ')
else:
    print ('Escolha invalida tente novamente')

print (f'Escolha da maquina: \033[35;3;100m{aleatorio}\033[m')

if escolha == '1':
    if aleatorio == 'Pedra':
        print ('EMPATE')
    elif aleatorio == 'Papel':
        print ('PERDEU')
    elif aleatorio == 'Tesoura':
        print ('GANHOU')   
    else:
        print ('Jogadinha invalida xuxu')    
elif escolha == '2':
    if aleatorio == 'Papel':
        print ('EMPATOU')
    elif aleatorio == 'Pedra':
        print ('GANHOU') 
    elif aleatorio == 'Tesoura':
        print ('PERDEU')      
    else:
        print ('Jogadinha invalida xuxu')    
elif escolha == '3':
    if aleatorio == 'Tesoura':
        print ('EMPATE')  
    elif aleatorio == 'Papel':
        print ('GANHOU')   
    elif aleatorio == 'Pedra':
        print ('PERDEU')    
    else:
        print ('Jogadinha invalida xuxu')    
else:
    print ('Jogadinha invalida xuxu')   