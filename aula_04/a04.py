'''
EXERCÍCIOS DE IF - IF/ELSE - IF/ELIF/ELSE
Escreva um programa que peça
ao usuário para digitar uma
letra.
Diga ao usuário se essa letra
é uma vogal ou uma consoante
'''

letra = input("Digite uma letra ")

if letra == 'a' or letra =='e' or letra =='i' or letra =='o' or letra =='u':
	print("vogal")
else:
	print("consoante")

'''
Escreva um programa que
peça três números ao usuário 
e mostre o maior deles
'''

n1 = int(input("Digite um número "))
n2 = int(input("Digite outro número "))
n3 = int(input("Digite outro número "))

if n1 > n2 and n1 > n3:
	print(n1, " é o maior")
if n2 > n1 and n2 > n3:
	print(n2, " é o maior")
else:
	print(n3, " é o maior")

'''
EXERCÍCIOS DE IF - IF/ELSE - IF/ELIF/ELSE
Escreva um programa
que pergunte ao usuário
em que turno ele(a) estuda
matutino = 'm';
vespertino = 'v';
noturno = 'n'
escreva "bom dia",
"boa tarde" ou "boa noite"
de acordo com a resposta
'''

turno = input("em qual turno vc estuda? (m, v, n) ")

if turno == 'm' or turno =='M':
	print("bom dia")
elif turno == 'v':
	print("boa tarde")
elif turno == 'n':
	print("boa noite")
else:
	print("não entendi, tente novamente")

'''
escreva um programa que peça três numeros ao usuário
considere esses números os índices de uma equação de
segundo grau
se o primeiro número for zero, diga ao usuário que essa
não é uma equação de segundo grau e encerre o programa
se o delta for negativo, diga ao usuário que a equação 
não tem raízes reais e encerre o programa
Calcule as raizes dessa equação e mostre os resultados no console
OBS.:
delta = b * b - 4 * a * c
x1 = (-b + math.sqrt(delta))/ (2 * a)
x2 = (-b - math.sqrt(delta))/ (2 * a)
'''

'''
escreva um programa que peça três numeros ao usuário
considere esses números os índices de uma equação de
segundo grau
se o primeiro número for zero, diga ao usuário que essa
não é uma equação de segundo grau e encerre o programa
se o delta for negativo, diga ao usuário que a equação 
não tem raízes reais e encerre o programa
Calcule as raizes dessa equação e mostre os resultados no console
OBS.:
delta = b * b - 4 * a * c
x1 = (-b + math.sqrt(delta))/ (2 * a)
x2 = (-b - math.sqrt(delta))/ (2 * a)
'''

import math
a = int(input("a = "))
b = int(input("b = "))
c = int(input("c = "))
if a == 0:
	print("não é uma equação de sgundo grau")
else:
	delta = b*b - 4*a*c
	if delta < 0:
		print("não tem raízes reais")
	else:
		x1 = (-b + math.sqrt(delta)) / (2 * a)
		x2 = (-b - math.sqrt(delta)) / (2 * a)
		print("as raízes são ", x1, " e ", x2)