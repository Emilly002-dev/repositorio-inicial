#desafio 72
extenso = ('zero', 'um', 'dois', 'três', 'quatro', 'cinco', 'seis', 'sete', 'oito', 'nove', 'dez', 'onze', 'doze', 'treze', 'quatroze', 'quinze', 'dezesseis', 'dezessete', 'dezoito', 'dezenove', 'vinte')



while True:
    try:
        numero = input('Digite um numero de zero ate vinte ou stop para sair: ').lower()
        if numero == 'stop':
            print ('PROGRAMA FINALIZADO') 
            break

        numero = int(numero)
        if numero < 0 or numero >20:
            print ('OPÇÃO INVALIDA TENTE NOVAMENTE')
        else:
            print (f'Você digitou o numero {extenso[numero]}')    
    except ValueError:    
        print ('DIGITE APENAS NUMEROS OU STOP')
print ('-=' * 20)        
# exercicio 73
colocacao = ('Palmeiras', 'São Paulo', 'Corinthians', 'Bahia', 'Fluminense', 'Athletico-PR', 'Bragantino', 'Grêmio', 'Chapecoense', 'Mirassol', 'Flamengo', 'Coritiba', 'Santos', 'Botafogo', 'Vitória', 'Remo-PA', 'Atlético Mineiro', 'Internacional', 'Cruzeiro', 'Vasco da Gama')

print ('^~' * 20)
print (f'Lista de times do Brasileirão: {colocacao}')
print ('^~' * 20)
print (f'Os cinco primeiros colocados são: {colocacao[:5]}')
print ('^~' * 20)
print (f'Os quatro ultimos são: {colocacao[16:]}')
print ('^~' * 20)
print (f'Times em ordem alfabetica: {sorted(colocacao)}')
print ('^~' * 20)
print (f'O Chapecoense está na posição {colocacao.index('Chapecoense')}°')
print ('^~' * 20)
print('FIM')
print ('-=' * 20)   
#desafio 74
import random

numeros = ()
for i in range (1,6):
    numeros += (random.randint(1,10),)
print (f'Os numeros sorteados foram: {numeros}')
print (f'O maior valor sorteado foi {max(numeros)}. E o maior valor sorteado foi {min(numeros)}')
print ('-=' * 20)  
#desafio 75
numeros = ()

for n in range (1,5):
    n = int(input('Digite um numero: '))
    lista = list(numeros)
    lista.append(n)
    numeros = tuple(lista)

print (f'Voce digitou os valores {numeros}')
print (f'O numero 9 apareceu {numeros.count(9)} vezes')   

if 3 in numeros:
    print (f'O numero 3 está na posição {numeros.index(3)+1}°')
else:
    print('O numero 3 não aparece em nenhuma posição')

print (f'Os valores pares digitados foram ', end ='')
for i in numeros:
    if i %2 ==0:
        print (i, end= ', ')
print ('-=' * 20) 
#desafio 76
lista = ('Pão', 2.50, 'Mussarela', 0.99, 'Queijo', 0.50, 'Pão de forma', 5.50, 'Presunto', 1.00, 'Carolina', 7.20, 'Bolo', 12.00, 'Sonho', 3.50, 'Coxinha', 1.99)

print ('=' * 40)
print ('LISTA DE PREÇOS'.center(len('=' * 40)))
print ('=' * 40)
for pos in range (0, len(lista)):
    if pos %2 ==0:
        print (f'{lista[pos]:.<30}', end = '')
    else:
        print (f'{lista[pos]:>5.2f}')
print ('=' * 40)     
print ('-=' * 20) 
#desafio 77
palavras = ('Python', 'Trabalho', 'Foco', 'Resiliencia', 'Esforco', 'Estudo', 'Curso', 'Praticar', 'Trabalhar')  

for palavra in palavras:
    print (f'\nNa palavra {palavra} temos', end= ' ')

    for letra in palavra:
        if letra.upper() in 'AEIOU':
            print (letra, end= ' ')    
