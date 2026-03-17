#desafio 78
numeros = []

for pos in  range (5):
    numeros.append(int(input(f'Digite um valor para a posição {pos}: ')))
print ('~' * 40)    
print (f'Voce digitou os valores {numeros}')
print (f'O maior valor digitado foi {max(numeros)} na posição {numeros.index(max(numeros))}\nE o menor valor digitado foi {min(numeros)} na posição {numeros.index(min(numeros))}')
print ('-=' * 20)
#desafio 79
numeros = []

while True:
   n=(float(input('Digite um valor a ser adicionado: ')))
   if n in numeros:
      print ('Valor ja adicionado, tente outro')
   else:
      numeros.append(n)
      print ('Valor adicionado com sucesso :)')
   
   escolha = input('Deseja continuar [S/N]? ')[0].upper()

   while escolha not in 'SN':
      print('Opção invalida tente novamente')
      escolha = input('Deseja continuar [S/N]? ')[0].upper()

   if escolha.upper() == 'N':
        break 
numeros.sort()
print('~'*20)
print (f'Você digitou os valores {numeros}')
print ('-=' * 20)
#desafio 80
lista =[]

for c in range (0,5):
    n = int(input('Digite um valor inteiro: '))
    if c == 0:
        lista.append(n)
        print('Valor adicionado no final da lista')
    else:
        pos = 0
        while pos < len(lista):
            if n <= lista[pos]:
                lista.insert(pos, n)
                print (f'Valor adicionado na posição {pos}')
                break
            pos += 1
print ('~' * 30)            
print (f'O valores inseridos ficaram na ordem {lista}')     
print ('-=' * 20)
#desafio 81
lista = []    

while True:
    n = int(input('Digite um valor: '))
    lista.append(n)
    escolha = input('Deseja continuar [S/N]? ').upper()[0]
    if escolha == 'N':
        break
       
print('~' * 30)    
print (f'Você digitou {len(lista)} elementos ')  
lista.sort(reverse = True)
print (f'Os valores em ordem decrescente são {lista}')  

if 5 in lista:
    print ('O numero 5 está na lista')
else:
    print ('O numero 5 não está na lista')
print ('-=' * 20)
#desafio 82
lista = []    

while True:
    n = int(input('Digite um numero: '))
    lista.append(n)
    e = input('Deseja continuar?[S/N] ').upper()[0]
    if e == 'N':
        break

par = []
impar = []
for n in lista:
    if n %2 == 0:
        par.append(n)
    else:
        impar.append(n)

lista.sort()

print('~' * 30)
print (f'A lista completa é {lista}')
print (f'A lista de pares é {par}')
print (f'A lista de impar é {impar}')   
print ('-=' * 20)
#desafio 83
expr = input('Digite sua expressão: ')
lista = []

for simb in expr:
    if simb == '(':
        lista.append('(')
    elif simb == ')':
        if len(lista) > 0:
            lista.pop()
        else:
            lista.append(')')
            break
if len(lista)  == 0:
    print ('Sua expressão está correta')  
else:
    print ('Sua expressão não está correta')