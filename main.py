#criando o front
from tkinter import *
#importando TKCALENDAR (KAROL)
from tkcalendar import Calendar, DateEntry
from tkinter import ttk 
from tkinter import messagebox
#importando views
from view import *




######### CORES ########
co1 = "#0000FF" #azul
co2 = "#00FFFF" #azul ciano
co3 = "#800080" #roxo
co4 = "#FFC0CB" # rosa
co5 = "#FFFFFF" # branco
co6 = "#000000" #preto 
co7 = "#808080" #cinza
font_menor_ainda = 'Arial 7 bold'
font_menor = 'Arial 9 bold'
font_media = 'Arial 10 bold'
font_maior = 'Arial 13 bold'

######### Criando janela de formulário ######## (KAROL)
#bg é a cor de fundo
#fg seria a cor da fonte 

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

app_nome = Label(frame_cima, text='FORMULÁRIO P.I.T', anchor=NW, font=(font_maior), fg=co6, bg=co4, relief='flat')
app_nome.place(x=10, y=20)

####função inserir, fazer as caixas de respostas funcionar (KAROL)
def inserir():
    nome = e_nome.get()
    email = e_email.get()
    telefone = phone_nome.get()
    dia = l_data.get()
    estado = l_estado.get()
    assunto = l_sobre.get()

    lista = [nome, email, telefone, dia, estado, assunto]
    if nome=='':
        messagebox.showerror('Erro', 'Nome não pode estar vazio')
    else:
        inserir_info(lista)
        messagebox.showinfo('Sucesso', 'Os dados foram inseridos.')

        e_nome.delete(0, 'end')
        e_email.delete(0, 'end')
        phone_nome.delete(0, 'end')
        l_data.delete(0, 'end')
        l_estado.delete(0, 'end')
        l_sobre.delete(0, 'end')

    for widget in frame_direita.winfo_children():
        widget.destroy()

    mostrar()

#função atualizar
global tree
def atualizar():
    try:
        treev_dados = tree.focus()
        treev_dicionario = tree.item(treev_dados)
        tree_lista = treev_dicionario['values']

        valor_id = tree_lista[0]
        
        e_nome.delete(0, 'end')
        e_email.delete(0, 'end')
        phone_nome.delete(0, 'end')
        l_data.delete(0, 'end')
        l_estado.delete(0, 'end')
        l_sobre.delete(0, 'end')

        e_nome.insert(0, tree_lista[1])
        e_email.insert(0, tree_lista[2])
        phone_nome.insert(0, tree_lista[3])
        l_data.insert(0, tree_lista[4])
        l_estado.insert(0, tree_lista[5])
        l_sobre.insert(0, tree_lista[6])


        ####função atualizar, fazer as caixas de respostas funcionar (KAROL)
        def update():
            nome = e_nome.get()
            email = e_email.get()
            telefone = phone_nome.get()
            dia = l_data.get()
            estado = l_estado.get()
            assunto = l_sobre.get()

            lista = [nome, email, telefone, dia, estado, assunto, valor_id]
            if nome=='':
                messagebox.showerror('Erro', 'Nome não pode estar vazio')
            else:
                atualizar_info(lista)
                messagebox.showinfo('Sucesso', 'Os dados foram atualizados.')

                e_nome.delete(0, 'end')
                e_email.delete(0, 'end')
                phone_nome.delete(0, 'end')
                l_data.delete(0, 'end')
                l_estado.delete(0, 'end')
                l_sobre.delete(0, 'end')
            for widget in frame_direita.winfo_children():
                 widget.destroy()

        mostrar()    
         #botão atualizar
        b_confirmar=Button(frame_baixo, text='Confirmar',command=update, width=10, font=('Ivy 7 bold'), bg=co2, relief='raised', overrelief='ridge')
        b_confirmar.place(x=105, y=370)

    except IndexError:
        messagebox.showerror('Erro', 'Selecione um dos dados na tabela')


 #deletar

def deletar():
    try:
        treev_dados = tree.focus()
        treev_dicionario = tree.item(treev_dados)
        tree_lista = treev_dicionario['values']
        
        valor_id = [tree_lista[0]]

        deletar_info(valor_id)
        messagebox.showinfo('Excluido com sucesso')
        for widget in frame_direita.winfo_children():
             widget.destroy()
        
        mostrar()

    except IndexError:
        messagebox.showerror('Erro', 'Selecione um dos dados na tabela')








######### caixas de respostas ########## (DÂMARIS)

###nome###

l_nome = Label(frame_baixo, text='NOME*', anchor=NW, font=(font_media), fg=co6, bg=co5, relief='flat')
l_nome.place(x=10, y=10)
e_nome = Entry(frame_baixo,width=45, justify='left', relief='solid')
e_nome.place(x=15, y=40)

##email##
l_email = Label(frame_baixo, text='E-MAIL*', anchor=NW, font=(font_media), fg=co6, bg=co5, relief='flat')
l_email.place(x=10, y=70)
e_email = Entry(frame_baixo,width=45, justify='left', relief='solid')
e_email.place(x=15, y=100)

#telefone
phone_nome = Label(frame_baixo, text='TELEFONE*', anchor=NW, font=(font_media), fg=co6, bg=co5, relief='flat')
phone_nome.place(x=10, y=130)
phone_nome = Entry(frame_baixo,width=45, justify='left', relief='solid')
phone_nome.place(x=15, y=160)


#data # biblioteca externa (KAROL)
l_data = Label(frame_baixo, text='DATA*', anchor=NW, font=(font_media), fg=co6, bg=co5, relief='flat')
l_data.place(x=10, y=190)
l_data = DateEntry(frame_baixo,width=12, background='darkblue', foreground='white', borderwidth=2, year=2026)
l_data.place(x=15, y=220)

#ESTADO (DAMARIS)
l_estado = Label(frame_baixo, text='ESTADO', anchor=NW, font=(font_media), fg=co6, bg=co5, relief='flat')
l_estado.place(x=160, y=190)
l_estado = Entry(frame_baixo,width=20, justify='left', relief='solid')
l_estado.place(x=160, y=220)


#SOBRE (DAMARIS)
l_sobre = Label(frame_baixo, text='INFORMAÇÃO EXTRA', anchor=NW, font=(font_media), fg=co6, bg=co5, relief='flat')
l_sobre.place(x=15, y=260)
l_sobre = Entry(frame_baixo,width=45, justify='left', relief='solid')
l_sobre.place(x=15, y=290)




############### INSERINDO BOTÕES ############# (KAROL)
#botão inserir
b_inserir=Button(frame_baixo, command=inserir, text='INSERIR', width=10, font=(font_menor), bg=co3, relief='raised', overrelief='ridge')
b_inserir.place(x=15, y=340)

#botão atualizar
b_atualizar=Button(frame_baixo, command=atualizar, text='ATUALIZAR', width=10, font=(font_menor), bg=co2, relief='raised', overrelief='ridge')
b_atualizar.place(x=105, y=340)

#botão deletar
b_deletar=Button(frame_baixo, command=deletar, text='DELETAR', width=10, font=(font_menor), bg=co7, relief='raised', overrelief='ridge')
b_deletar.place(x=195, y=340)


####################### FRAME DIREITO ####################### (KAROL)

def mostrar():

    global tree

    lista = mostrar_info()
    #nome das colunas 
    tabela_head = ['Id','NOME', 'EMAIL', 'TELEFONE', 'DATA', 'ESTADO', 'SOBRE']

    tree = ttk.Treeview(frame_direita, selectmode="extended", columns=tabela_head, show="headings")

    # vertical scrollbar
    vsb = ttk.Scrollbar(frame_direita, orient="vertical", command=tree.yview)

    # horizontal scrollbar
    hsb = ttk.Scrollbar(frame_direita, orient="horizontal", command=tree.xview)

    tree.configure(yscrollcommand=vsb.set, xscrollcommand=hsb.set)

    tree.grid(column=0, row=0, sticky='nsew')
    vsb.grid(column=1, row=0, sticky='ns')
    hsb.grid(column=0, row=1, sticky='ew')
    frame_direita.grid_rowconfigure(0, weight=12)

    hd=["nw","nw","nw","nw","nw","center","center"] #orientação das colunas - nw(canto esquerdo)
    h=[30,170,140,100,120,50,100]
    n=0

    for col in tabela_head:
        tree.heading(col, text=col.title(), anchor=CENTER)
        # adjust the column's width to the header string
        tree.column(col, width=h[n],anchor=hd[n])
        n+=1
    for item in lista:
        tree.insert('', 'end', values=item)

#chamando a função mostrar (Karol)
mostrar()












































janela.mainloop()

