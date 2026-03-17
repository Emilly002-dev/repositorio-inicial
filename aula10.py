#desafio 57
genero = input('Informe seu genero [M/F]: ').upper()[0]

while genero not in ('M', 'F'):
    genero = input('Dados invalidos, por favor informe seu genero: ').upper()[0]
print ('Dado registrado') 
print ('----------=-----------') 
#desafio 58
import random
numero = random.randint (0,10 )
print ('-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=')
print ('\033[4;44;31mVOU PENSAR EM UM NUMERO ENTRE 0 A 10. TENTE ADVINHAR\033[m')
print ('-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=')
s = int(input('Qual numero eu pensei? '))
print (f'O numero escolhido foi {numero}') 
while s != numero:
    d= int(input('Você errou\nTente novamente: '))         
    print (f'O numero escolhido foi {numero}')     

print ('Acertou parabens') 
print ('----------=-----------') 
#desafio 59
import time
escolha = 0
print('-=-=-=-=-=-=-=-=-=-=-=-=-')
n1= int(input('Escolha o primeiro numero: '))
n2= int(input('Escolha o segundo numero: '))
print('-=-=-=-=-=-=-=-=-=-=-=-=-')
time.sleep(1)
while escolha != 5:
    print ('[1]somar 🧮\n[2]multiplicar ✖️\n[3]maior 🔝\n[4]novos numeros 🔄\n[5]sair do programa 🚪')
    escolha = int(input('Qual a sua escolha: '))
    if escolha not in (1, 2, 3, 4, 5):
        print('-=-=-=-=-=-=-=-=-=-=-=')
        print ('Opção invalida tente novamente 😢')
        print('-=-=-=-=-=-=-=-=-=-=-=')

    if escolha == 1:
        time.sleep (1)
        print('-=-=-=-=-=-=-=-=-=-=-=')
        print (f'A soma entre os numeros {n1} e {n2} tem com o resultado {n1 + n2}')
        print('-=-=-=-=-=-=-=-=-=-=-=')
        time.sleep (1)
    elif escolha == 2:
        time.sleep (1)
        print('-=-=-=-=-=-=-=-=-=-=-=')
        print(f'A multiplicação entre os numeros {n1} e {n2} tem com o resultado {n1 * n2}')
        print('-=-=-=-=-=-=-=-=-=-=-=')
    elif escolha == 3:
        time.sleep (1)
        if n1 > n2:
            print('-=-=-=-=-=-=-=-=-=-=-=')
            print (f'O numero maior é {n1}')
            print('-=-=-=-=-=-=-=-=-=-=-=')
        elif n2 > n1:
            print('-=-=-=-=-=-=-=-=-=-=-=')
            print (f'O numero maior é {n2}')
            print('-=-=-=-=-=-=-=-=-=-=-=')
        else:
            print('-=-=-=-=-=-=-=-=-=-=-=')
            print ('Os dois numeros são iguais')
            print('-=-=-=-=-=-=-=-=-=-=-=')
    elif escolha == 4:
        time.sleep (1)
        print('-=-=-=-=-=-=-=-=-=-=-=')
        n1= int(input('Escolha o primeiro numero: '))
        n2= int(input('Escolha o segundo numero: '))
        print('-=-=-=-=-=-=-=-=-=-=-=')
        time.sleep(1)

print ('Fim do programa')  
print ('----------=-----------')       
#desafio 60
numero = int(input('Digite um numero para descobrir seu fatorial: '))
contador = numero 
fatorial = 1
sequencia = ''

while contador > 0:
    fatorial *= contador 
    sequencia += str(contador)

    if contador > 1:
        sequencia += ' x '

    contador -= 1   

print(f'{numero}! = {sequencia} = {fatorial}')
print ('----------=-----------')   
#desafio 61
primeiro = int (input('Primeiro termo: '))
razao = int (input('Razão: '))
termo = primeiro 
cont = 1

while cont <= 10:
    print (f'{termo} - ', end =' ' )
    termo += razao
    cont += 1
print ('FIM')    
print ('-=' * 10)
#desafio 63
numero = int(input('Quantos termos você quer ver da sequencia de Fibonacci? '))
t1 = 0
t2 = 1
print (f'{t1} - {t2} - ', end=' ')

cont = 3

while cont <= numero:
    t3 = t1 + t2
    print (f'{t3} - ', end=' ')
    t1 = t2
    t2 = t3
    cont += 1
print ('FIM')  
print ('-=' * 10)
#desafio 64
cont = 0 
soma = 0
num = int(input('Digite um numero: '))

while num != 999:
    cont += 1
    soma += num
    num = int(input('Digite um numero: '))

print (f'A soma dos numeros da o resultado {soma}')   
print ('-=' * 10)
#desafio 65
numeros = []

num = int (input('Digite um numero: '))
numeros.append(num)


continuar = input('Deseja continuar? [S/N] ').upper()

while continuar != 'N':
    num = int (input('Digite um numero: '))
    numeros.append(num)
    continuar = input('Deseja continuar? [S/N] ').upper()

maior = max(numeros) 
menor = min(numeros)
media = sum(numeros)/ len(numeros)
print (f'A media entre os numeros fica {media :.2f} e o maior numero é {maior} e o menor numero é {menor}' )
print ('-=' * 10)
