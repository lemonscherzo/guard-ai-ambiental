import sqlite3


def autenticar_operador(usuario, senha):
    conexao = sqlite3.connect("monitoramento_ambiental.db")
    cursor = conexao.cursor()

    query = "SELECT * FROM operadores WHERE usuario = ? AND senha = ?"
    cursor.execute(query, (usuario, senha))

    resultado = cursor.fetchone()
    conexao.close()
    return resultado