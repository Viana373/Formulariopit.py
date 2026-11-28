#importando SQLlite
import sqlite3 as lite

#criando conexão com banco de dados (DAMARIS)
con = lite.connect('dados.db')

lista = ['Joao Futi','joao@mail.com', 123456789, "12/19/2010", 'Normal', 'gostaria de uma consulta pessoalmente']


#inserir inforações vulgo fazendo os botões funcionar
with con:
    cur = con.cursor()
    query = "INSERT INTO formulario(nome, email, telefone, dia_em, estado, assunto) VALUES (?, ?, ?, ?, ?, ?) "
    cur.execute(query, lista)