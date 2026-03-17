#desafio 84
pessoa = []
grupo = []
maior = menor = ''

while True:
    pessoa.append(input('Nome: '))
    pessoa.append(int(input('peso: ')))
    if len(grupo) == 0:
        maior = menor = pessoa[1]
    else:
        if pessoa[1] > maior:
            maior = pessoa [1]
        if pessoa[1] < menor:
            menor = pessoa[1]
    grupo.append(pessoa[:])
    pessoa.clear()
    e = input('Deseja continuar? [S/N] ').upper()[0]
    if e == 'N':
        break

print (f'Ao todo voce cadastrou {len(grupo)} pessoas.')
print(f'O maior peso foi de {maior}kg. Peso de ', end = ' ')
for p in grupo:
    if p[1] == maior:
        print(p[0])
print (f'E o menor peso foi {menor}kg. Peso de ', end = ' ')
for p in grupo:
    if p[1] == menor:
        print(p[0])
print ('-=' * 20)     
#desafio 85
numeros= [[], []]

for n in range (1,8):
    valores = int(input(f'Digite o {n}° numero: '))
    numeros.append(valores)
   
    if valores % 2 == 0:
        numeros[0].append(valores)
    else:
        numeros[1].append(valores)

print ('~' * 30)
print(f'Os valores pares adicionados foram {numeros[0]} e os impares foram {numeros[1]}')   
print ('-=' * 20)  
#desafio 86
matriz = [[0, 0, 0], [0, 0, 0], [0, 0, 0]]    
for l in range (0,3):
    for c in range(0,3):
        matriz[l][c]= int(input(f'Digite um valor para [{l},{c}]: '))
print('~' * 30)
for l in range (0,3):
    for c in range(0,3):
        print (f'[{matriz [l][c]:^5}]', end= '')
    print()  
print ('-=' * 20) 
#desafio 87
matriz = [[0, 0, 0], [0, 0, 0], [0, 0, 0]]   
soma = 0
coluna = 0

for l in range (0,3):
    for c in range(0,3):
        matriz[l][c]= int(input(f'Digite um valor para [{l},{c}]: '))

        if matriz[l][c] %2 == 0:
            soma += matriz[l][c]

        if c == 2:
            coluna += matriz[l][c] 
    
print('~' * 30)

for l in range (0,3):
    for c in range(0,3):
        print (f'[{matriz [l][c]:^5}]', end= '')
    print()

print(f'A soma de valores pares é igual a {soma}')
print(f'A soma da terceira coluna é igual a {coluna}') 
print(f'O maior numero digitado da segunda linha foi {max(matriz[1])}')
print ('-=' * 20) 
#desafio 88
import random 
import time
jogos = []

print('~' * 40)
print('JOGOS DA MEGA SENA 🎲'.center(len('~' * 40)))
print ('~' * 40)
escolha = int(input('Quantos jogos seram criados? '))
time.sleep(1)

print (f'SORTEANDO {escolha} jogos'. center(30,'='))

for i in range(escolha):
    jogo= random.sample(range(1,61),6)
    jogos.append(sorted(jogo))
    
    print(f'Jogo {i+1}: {jogos[i]}') 
    time.sleep(1)  

print('BOA SORTE'. center(30))    
print ('-=' * 20) 
#desafio 89
print('^' * 30)
print('QUADRO DE NOTAS'.center(len('^' * 30)))
print('^' * 30)
boletim = []

while True:
    aluno = input('Nome: ')
    nota = float(input('1° nota: '))
    nota2 = float(input('2° nota: '))
    boletim.append([aluno, nota, nota2])

    escolha = input('Deseja continuar?[S/N] ').upper()[0]

    if escolha == 'N':
        print('~' * 30)
        break

for i, a in enumerate(boletim):
    media = (a[1] + a[2]) /2
    print (f'{i:<4} {a[0]:<10} {media:.2f}')
print ('~' * 30) 

while True:
    notas = int(input('Mostrar notas de qual aluno?(999 para interromper) '))
    print (f'Notas de {boletim[notas][0]} são {boletim[notas][1:]}')
    if notas == 999:
        break
print ('Fim do programa'.center(30))  