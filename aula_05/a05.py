frutas = ["maçã", "banana", "melancia"] # cria uma lista chamada frutas
tropical = ["maracujá", "pitaya", "abacaxi"] # cria uma lista chamada tropical
print(frutas) #escreve a lista no console
frutas[2] = "morango" # troca o terceiro elemnto por "morango"
frutas.append("cereja") # coloca cereja no final da lista frutas
frutas.insert(1, "laranja") # insere laranja como segundo elemento da lista frutas
frutas.extend(tropical) # coloca os elementos da lista tropical no final da lista frutas
frutas.remove("banana") # remove o elemento banana
frutas.pop(2) # remove o terceiro elemento da lista frutas
frutas.pop() # remove o último elemento da lista
# frutas.clear() # limpa a lista, deixando-a vazia
del tropical # apaga a lista tropical (ela NÃO existe mais a partir deste ponto)
frutas.sort()
print(frutas)
frutas.sort(reverse = True)
print(frutas) # escreve a lista no console
if "melancia" in frutas: # testa se tem melancia
	print("tem melancia")
else: # executa se o teste do if deu 
	print("não tem melancia")

print() # pula uma linha no console

minha_lista = range(3, 58, 4)
for numero in minha_lista:
	print(numero)

'''
Faça um programa que peça ao usuário(a)
um número inteiro e escreva no console
a tabuada desse número
'''

n = int(input("Digite um número "))
for i in range(1, 11):
	print(n, " x ", i, " = ", i*n)