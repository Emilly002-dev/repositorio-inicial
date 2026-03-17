#exercicio 3/4
nome = input ('Digite o seu nome: ')

print (f'Olá, \033[3;31m{nome}\033[m prazer em te conhcer')

mes =  (input('Qual o seu mês de nascimento? '))
dia =  (input('Qual dia você nasceu? '))
ano =  (input('E qual o ano que nasceu? '))

print (f'Então você nasceu na data \033[7;47m {dia}/{mes}/{ano} \033[m')

print ('----------------=-----------')
#exercicio 5
num1 = 10
num2 = 12
soma = num1 + num2
print (f'O resultado da soma entre \033[3m{num1}\033[m e \033[3m{num2}\033[3m dá o total de \033[4m{soma}\033[m')