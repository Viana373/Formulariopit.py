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

frame_baixo = Frame(janela, width=310, height=400, bg=co5, relief= 'flat')
frame_baixo.grid(row=1, column=0, sticky=NSEW, padx=0, pady=1)

frame_direita = Frame(janela, width=588, height=400, bg=co7, relief= 'flat')
frame_direita.grid(row=0, column=1, rowspan=2, padx=1,pady=0, sticky=NSEW)

######### títulos do frame ########## (DÂMARIS)

app_nome = Label(frame_cima, text='FORMULÁRIO P.I.T', anchor=NW, font=('Ivy 13 bold'), fg=co6, bg=co4, relief='flat')
app_nome.place(x=10, y=20)

######### caixas de respostas ########## (DÂMARIS)

l_nome = Label(frame_baixo, text='NOME*', anchor=NW, font=('Ivy 10 bold'), fg=co6, bg=co4, relief='flat')
l_nome.place(x=10, y=10)
teste doe autor




janela.mainloop()


