#criando o front
from tkinter import *

######### CORES ########
co1 = "#0000FF" #azul
co2 = "#00FFFF" #azul ciano
co3 = "#800080" #roxo
co4 = "#FFC0CB" # rosa
co5 = "#FFFFFF" # branco
co6 = "#000000" #preto 
co7 = "#808080" #cinza

######### Criando janela de formulário ######## (KAROL)




janela = Tk()
janela.title("") #por o título da janela, de que vai ser o formulário
janela.geometry('1043x453')
janela.configure(background=co7)
janela.resizable(width=FALSE, height=FALSE)


############### dividindo a janela ######## (KAROL)

frame_cima = Frame(janela, width=310, height=50, bg=co4, relief= 'flat')
frame_cima.grid(row=0, column=0)

frame_baixo = Frame(janela, width=310, height=50, bg=co4, relief= 'flat')
frame_baixo.grid(row=0, column=0)

janela.mainloop()


