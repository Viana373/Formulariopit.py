#importando SQLlite
import sqlite3 as lite

# CRUD

# Creaty = Inserir / criar
# Ready = Acessar / mostrar
# Update = Atualizar
# Delete = Deletar / apagar
#criando conexão com banco de dados (DAMARIS)
con = lite.connect('dados.db')


#inserir informações vulgo fazendo os botões funcionar
def inserir_info(i):
    with con:
        cur = con.cursor()
        query = "INSERT INTO formulário(nome, email, celular, data_em, estado, assunto) VALUES (?, ?, ?, ?, ?, ?) "
        cur.execute(query, i)



# Acessar informacoes
def mostrar_info():
    lista = []
    with con:
        cur = con.cursor()
        query="SELECT * FROM formulário"
        cur.execute(query)
        info = cur.fetchall()
        print (info)
        for i in info:
            lista.append(i)
    return lista


'''
lista = ['joao', 1]
# Atualizar informacoes
with con:
    cur = con.cursor()
    query = "UPDATE formulário SET nome =? WHERE id =? "
    cur.execute(query,lista)


lista = [1]
# Deletar informacao
with con:
    cur = con.cursor()
    query = "DELETE FROM formulário WHERE id =? "
    cur.execute(query, lista)
'''