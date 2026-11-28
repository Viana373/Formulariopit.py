#importando SQLlite
import sqlite3 as lite

#criando conexão com banco de dados (DAMARIS)
con = lite.connect('dados.db')

lista = ['Joao Ricardo','joao@mail.com', 123456789, "12/19/2010", 'Normal', 'gostaria de uma consulta pessoalmente']


# CRUD

# Creaty = Inserir / criar
# Ready = Acessar / mostrar
# Update = Atualizar
# Delete = Deletar / apagar

#inserir informações vulgo fazendo os botões funcionar
with con:
    cur = con.cursor()
    query = "INSERT INTO formulário(nome, email, telefone, dia_em, estado, assunto) VALUES (?, ?, ?, ?, ?, ?) "
    cur.execute(query, lista)

# Acessar informacoes
with con:
    cur = con.cursor()
    query="SELECT * FROM formulário"
    cur.execute(query)
    info = cur.fetchall()
    print (info)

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
