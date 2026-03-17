#desafio 66
cont = 0 
soma = 0

while True:
    num = int(input('Digite um numero (999 para parar): '))
    if num == 999:
        break
    soma += num
    cont += 1
print (f'a soma dos \033[31m{cont}\033[m valores é \033[32m{soma}\033[m')
print ('-=' *10)
#desafio 67
while True:
    tabuada = int(input('Qual tabuada de multiplicação quer ver? '))
    if tabuada < 0:
        break

    for i in range (1, 11):
        print (f'{tabuada} x {i} = {tabuada * i}')
print ('-=' *10)
#desafio 68
import random
import time

vitoria = 0

print ('-=' * 20)
print ('\033[3;46;31mHORA DE JOGAR ÍMPAR OU PAR\033[m'.center(len('-=' * 20)))
print ('-=' * 20)

while True:
    num = int(input('Digite um numero: '))
    escolha = input('Deseja IMPAR ou PAR [I/P]: ').upper()
    time.sleep(1)

    maquina = random.randint(1,11)
    soma = num + maquina
    time.sleep(1)

    print ('-=' * 20)
    print(f'Você jogou {num} e o computador {maquina}. Tendo o total de {soma}')   

    if soma % 2 != 0:
        resultado = 'IMPAR'
    else:
        resultado = 'PAR'
    print (f'\033[31m{resultado}\033[m')
    print ('-=' * 20)

    if (resultado == 'PAR' and escolha == 'P') or (resultado == 'IMPAR' and escolha == 'I' ):
        print ('\033[32m✅VOCÊ VENCEU. Vamos continuar jogando...\033[m')
        vitoria += 1
    else:
        print('\033[31m❌GAME OVER. Boa sorte na proxima vez\033[m')    
        break
    
print (f'O seu total de vitorias foi {vitoria}. Parabéns.')  
print ('-=' *10)
#desafio 69
homem = 0
tot18 = 0
soma = 0

while True:
    print ('-=' * 20)
    print ('CADASTRO DE CLIENTE'.center(len('-=' * 20)))
    print ('-=' * 20)
    try:
        idade = int(input('DIGITE A SUA IDADE: '))
    except ValueError:
        print ('Opção invalida tente novamente') 
        idade = int(input('DIGITE A SUA IDADE: '))
    if idade >= 18:
        tot18 += 1

    genero = input('Digite o seu genero [F/M]: ').upper()  
    if genero != 'F' and genero != 'M':
        print ('Opção invalida tente novamente') 
        genero = input('Digite o seu genero [F/M]: ').upper() 
    if genero == 'M':
        homem += 1    

    escolha = input('Deseja continuar [S/N]: ').upper()
    if escolha != 'S' and escolha != 'N':
        print('Opção invalida tente novamente')
        escolha = input('Deseja continuar [S/N]: ').upper()
    
    if genero == 'F' and idade >=18:
        soma += 1

    if escolha == 'N':
        print ('-=' * 20)
        print ('FIM DO PROGRAMA'.center(len('-=' * 20)))
        print ('-=' * 20)
        break

print (f'Total de pessoas com mais de 18 anos: {tot18}')
print (f'O total de homens cadastrados é: {homem}')
print (f'E o total de mulheres com mais de 18 anos é: {soma}')
print ('-=' *10)
#desafio 70 
mil = 0 
valor_final=  []
cont = 0
menor = 0
barato = ' '

print ('-=' * 20)
print ('\033[31mLOJAS MIL\033[m'.center(len('-=' * 20)))
print ('-=' * 20)

while True:
    
    produto = input('Digite o nome do produto: ')
   
    try:
        preco = float(input('Qual o valor do produto? '))
    except ValueError:
        print ('Opção invalida tente novamente')
        preco = float(input('Qual o valor do produto? '))
    valor_final.append(preco)
    cont += 1

    if preco >= 1000:
        mil +=1
    
    if cont == 1 or preco < menor:
        menor = preco 
        barato = produto 

    escolha = ' '    
    while escolha not in 'SN':
        escolha = input('Deseja continuar [S/N]? ').upper()[0]
        if escolha != 'S' and escolha != 'N':
            print('Opção invalida tente novamente')
            escolha = input('Deseja continuar [S/N]? ').upper()[0]

    if escolha == 'N':
        print ('-=' * 20)
        print ('\033[31mFIM DAS COMPRAS\033[m'.center(len('-=' * 20)))
        print ('-=' * 20)
        break

total = sum(valor_final) 

print (f'O total gasto na compra é R${total}')
print (f'Tem {mil} produtos a cima de R$1000') 
print (f'O produto mais barato foi {barato} que custa R${menor}')
print ('-=' *10)
#desafio 71
print ('~~' * 20)
print ('🤑BANCO DEV🤑'.center(len('~~' * 20)))
print ('~~' * 20)

valor = int(input('Qual valor deseja sacar? R$'))
total = valor
cedula = 50
total_cedula = 0

while True:
    if total >= cedula:
        total -= cedula
        total_cedula += 1
    else:
        if total_cedula > 0:
            print (f'O total de {total_cedula} cedulas de R${cedula}')
            if cedula == 50:
                cedula = 20
            elif cedula == 20:
                cedula = 10
            elif cedula == 10:
                cedula = 1
            total_cedula = 0
            if total == 0:
                break

print ('~~' * 20)
print ('VOLTE SEMPRE')