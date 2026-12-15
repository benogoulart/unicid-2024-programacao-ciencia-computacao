from turtle import *

# desenha uma estrela de 7 pontas
distancia = 100
angulo = 154.3
bgcolor('black')
color('white')
pensize(3)
for i in range(7):
	forward(distancia)
	right(angulo)

# move a tartaruga para a esquerda para iniciar outro desenho

right(180)
penup()
forward(100)
pendown()
right(180)

#  Exercicio dos circulos

raio = 6
pensize(6)
cor1 = 'white'
cor2 = 'red'
cor = ''

for i in range(1, 8):
	if cor == cor1:
		cor = cor2
	else:
		cor = cor1
	color(cor)
	circle(raio * i)
	penup()
	right(90)
	forward(raio)
	left(90)
	pendown()
	


#======================================

from turtle import *

bgcolor('black')

raio = 6
pensize(6)
cor1 = 'white'
cor2 = 'red'
cor = ''
i = 1

while i < 8:
	if cor == cor1:
		cor = cor2
	else:
		cor = cor1
	color(cor)
	circle(raio * i)
	penup()
	right(90)
	forward(raio)
	left(90)
	pendown()
	i = i + 1

'''
escreva um programa utilizando
o turtle em que, ao clicar na tela,
a tartaruga se move até aquela direção
'''

'''
crie um programa, utilizando
a turtle, no qual o usuário
controla a tartaruga utilizando
o teclado
'''







'''from turtle import *

forward(40)
left(45)
color('red')
forward(100)
left(45)
color('blue')
forward(100)'''


'''
https://docs.python.org/3/library/turtle.html
'''






