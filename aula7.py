
#exercicio 16
import math
num = float (input('Digite um numero real: '))
print (f'O numero \033[34m{num}\033[m tem a parte inteira \33[34m{math.floor (num)}\033[m')
print ('-------=------')
#exercicio 17
oposto= float (input('Qual o comprimento do cateto oposto? '))
adjacente = float (input('Qual o comprimento do cateto adjacente? '))
import math
hipotenusa= math.hypot (oposto, adjacente)
print (f'A hipotenusa desses numeros é \033[30;7m{hipotenusa :.2f}\033[m')
print('-------=-----')
#exercicio 18
angulo = int (input('Digite um angulo: '))
import math
cos =math.cos(angulo)
tan =math.tan(angulo)
seno =math.sin(angulo)

print (f'O valor de cosseno do angulo é\033[33m{cos :.2f}\033[m\n a tangente é\033[33m{tan :.2f}\033[m\n e o seno é\033[33m{seno :.2f}\033[m')
print ('-------=-----')
#exercicio 19
import random
alunos = ['Julia', 'Maria', 'Pedro', 'Miguel', 'Felipe', 'Emilly']
sorteio = random.choice(alunos)

print (f'O aluno sorteado para apagar o quadro foi \033[4;45;32m{sorteio}\033[m')
print('------=----')
#exercicio 20
aluno1 = input ('Digite um nome: ')
aluno2 = input ('Digite um nome: ')
aluno3 = input ('Digite um nome: ')
aluno4 = input ('Digite um nome: ')
from random import shuffle
lista = [aluno1, aluno2, aluno3, aluno4]
shuffle(lista)

print (f'A ordem de sorteio fica \033[46m{lista}\033[m')
print ('--------=-------')
#exercicio 21