#exercicio 7
num1 = int (input('Digite um numero: '))
menos = num1 - 1
mais = num1 + 1

print (f'O numero \033[5;31m {num1}\033[m tem como seu sucessor \033[31m {mais}\033[m e seu antecessor \033[31m{menos}\033[m')

d = num1 * 2
t = num1 * 3
q = num1 ** (1/2)

print (f'O dobro do numero é\033[36m {d}\033[m o triplo \033[36m{t}\033[m e a raiz quadrada é \033[36m{q :.2f}\033[m')

print ('--------------=---------')
#exercicio 8
nota1 = float (input('Digite sua primeira nota: '))
nota2 = float (input('Digite sua segunda nota: '))
resultado = (nota1 + nota2)/2

if resultado >= 5:
    print (f'Sua media final ficou em\033[34;4m{resultado}\033[m, parabens você passou de ano')
else:
    print (f'Sua media final ficou em \033[31;4m{resultado}\033[m, não passou pode ir estudar mais')
print ('------------=--------')
#exercicio 9
metros = 4
c = metros * 100
m = metros * 1000

print (f'O valor\033[45m{metros}\033[m convertido em centimetros fica\033[35m{c :.2f}\033[m e em milimetros\033[35m{m :.2f}\033[m')
print('--------------=---------------------')
#exercicio 10
import time
carteira = float (input('Quanto de valor quer converter? '))
dolar = carteira / 3.27

print (f'Com a conversão você tem \033[46mR${dolar :.2f}\033[m em dolar')
print('-------=-----')
#exercicio 11
largura = float (input('Qual a largura da parede? '))
altura = float (input('Qual a alura da parede? '))
print ('Processando...')
time.sleep(2)
area= altura * largura
tinta = area /2

print (f'Você ira precisar de {tinta}litros de tinta para pintar a parede da cor \033[36mciano\033[m')
print ('--------=-------')
#exercicio 12
preco_produto = float(input('Digite o valor do produto: '))
porcentagem = (15 /100) *preco_produto
novo_preco = preco_produto - porcentagem 

print (f'O valor atualizado com 5% de desconto fica \033[32m{novo_preco :.2f}\033[m')
print ('---------=-------')
#exercicio 13
salario = (float(input('Digite o seu salario: ')))
porcentagem = (salario*15)/100
novo_salario = porcentagem + salario

print (f'Seu novo salario foi atualizado para \033[100m{novo_salario :.2f}\033[m')
print('-------=--------')
#exercicio 14
temperatura= 24
f = ((9+temperatura)/0.5)+ 32

print (f'A temperatura convertida fica \033[31m{f}\033[m')
print('--------=-------')
#exercicio 15
km = int (input('Digite o kilometro percorrido: '))
dia = int (input('Quantos dias foram percorridos? '))
preco_a_pagar = (dia * 60) + (km * 0.15)

print (f'O valor a pagar fica no total de R$\033[35m{preco_a_pagar}\033[m')