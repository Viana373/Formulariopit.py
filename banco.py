#importando SQLlite
import sqlite3 as lite

#criando conexão
con = lite.connect ('dados.db')

#criando tabela 
with con:
    cur = con.cursor()
    cur.execute("CREATE TABLE formulário(id INTEGER PRIMARY KEY AUTOINCREMENT, nome TEXT, email TEXT, telefone TEXT, dia_em DATE, estado TEXT, assunto, TEXT )")
