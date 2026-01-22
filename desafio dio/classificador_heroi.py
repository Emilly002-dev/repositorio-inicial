#Saber nome e xp do jogador 
#Analizar nivel 







usuario = input ('Qual o nome do seu usuario (apenas caracteres)? ')
xp = int (input('Quando de xp adquiriu? '))

if (xp <= 1000):
    nivel = 'ferro'
elif (xp >= 1001 and xp <= 2000):
    nivel = 'Broze'       
elif (xp >= 2001 and xp <= 5000):
    nivel = 'Prata'
elif (xp >= 7001 and xp <= 8000):
    nivel = 'Platina'
elif (xp >= 8001 and xp <= 9000):
    nivel = 'Ascendente'  
elif (xp >= 9001 and xp <= 10000):
    nivel = 'Imortal'
else:
    nivel = 'Radiante'

print (f'O Heroi de nome {usuario} está no nivel **{nivel}**')        






#Se XP for menor do que 1.000 = Ferro
#Se XP for entre 1.001 e 2.000 = Bronze
#Se XP for entre 2.001 e 5.000 = Prata
#Se XP for entre 5.001 e 7.000 = Ouro
#Se XP for entre 7.001 e 8.000 = Platina
#Se XP for entre 8.001 e 9.000 = Ascendente
#Se XP for entre 9.001 e 10.000= Imortal
#Se XP for maior ou igual a 10.001 = Radiante