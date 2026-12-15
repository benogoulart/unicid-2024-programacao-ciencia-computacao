'''
import tkinter as tk
import random as rnd

def on_btn1_click():
	txt = entry.get()
	label.config(text=txt, bg="lightgreen")
	btn1.config(text="Clicou em mim", bg="pink")
	app.configure(bg="purple")

app = tk.Tk()
app.geometry("300x200")
app.configure(bg="lightblue")

#== ELEMENTOS GRÁFICOS ===
entry = tk.Entry(app, width=30)
entry.pack(pady=20)

label = tk.Label(app, text="UNICID", bg="yellow", width=20, height=2)
label.pack(pady=10)

btn1 = tk.Button(app, text="Clique aqui", command=on_btn1_click, bg="green", width=20, height=2)
btn1.pack(pady=10)

#=================
app.mainloop()
'''

'''
#=== USO DE ARQUIVOS .py =====
from dados.func import *

escrever_ola()
escrever_adeus()
print(matriz[1][0])
matriz[1][0] = 8
print(matriz[1][0])
'''

'''
#==== LISTAS MULTIDIMENSIONAIS ====
mono_list = [2, 34, 1, 28]
print(mono_list[1])

lista_bidimensional = [ [52, 75, 10,90], [32, 37, 19], [25, 1, 0, 202]]
print( lista_bidimensional[0] )
print( lista_bidimensional[0][1] )
lista_bidimensional[0][1] = 12
print( lista_bidimensional[0][1] )
print(lista_bidimensional)
'''

'''
import tkinter as tk


app = tk.Tk()

app.mainloop()
'''




'''import tkinter as tk

def on_btn1_click():
    label.config(text="Texto do label alterado")
    btn1.config(text="Botão clicado")

app = tk.Tk()
app.geometry("400x200")
app.configure(bg="lightblue")

label = tk.Label(app, text="Texto do label original", bg="yellow", width=20, height=2)
label.pack(pady=10)

entry = tk.Entry(app, width=30)
entry.pack(pady=10)

btn1 = tk.Button(app, text="Clique aqui", command=on_btn1_click, bg="green", width=20, height=2)
btn1.pack(pady=10)

app.mainloop()'''