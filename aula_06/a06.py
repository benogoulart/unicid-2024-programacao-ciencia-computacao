# pede um numero inteiro ao usuário e converte para int:
n = input("Digite um número inteiro ")
n = int(n)
# cria a variável que armazena a soma
mult = 1
# itera entre zero até o número escolhido, somando
for i in range(1, n+1):
	mult = mult * i

print("o resultado é: ", mult)

#====================================================

cores = ["amarelo", "branco", "vermelho", "azul", "verde", "cinza", "preto"]

print(cores)

cores.pop(3)
cores.pop(2)
cores.pop(0)

print(cores)

#=================================================================

lista = [3, 5, 8, 2, 4, 6, 12, 5, 10]
maior = lista[0] # guarda o primeiro elemento da lista na variavel maior

for i in range(len(lista)): # cria um loop em um range de zero até o tamanho da lista
	if lista[i] > maior: # se o elemento atual for maior do que a variavel maior
		maior = lista[i] # guarda o elemento atual na var maior
	print("testando o",  i+1, "º numero da lista")
	print("o maior até agora é o", maior)
	print()
print("O maior número da lista é", maior) # escreve o maior elemento da lista no console

#=================================================

n = int(input("Digite um número inteiro entre 1 e 10 "))

while n < 1 or n > 10:
	print("O número deve estar entre 1 e 10!!")
	n = int(input("Digite um número inteiro entre 1 e 10 "))

print("você digitou", n)

#==============================================

lista = [3, 5, 8, 2, 4, 6, 12, 5, 10]
maior = lista[5] # guarda o primeiro elemento da lista na variavel maior

lista_de_indices = range(len(lista))
print(lista_de_indices)
print()


for i in lista_de_indices: # cria um loop em um range de zero até o tamanho da lista
	if lista[i] > maior: # se o elemento atual for maior do que a variavel maior
		maior = lista[i] # guarda o elemento atual na var maior
	print("testando o",  i+1, "º numero da lista")
	print("o maior até agora é o", maior)
	print()
print("O maior número da lista é", maior) # escreve o maior elemento da lista no console










