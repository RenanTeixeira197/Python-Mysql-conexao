# Conexão com o banco de dados MySQL e consulta de dados
import mysql.connector

def criar_conexao():
    try:
        conexao = mysql.connector.connect(
            host = "localhost",
            user = "root",
            password = "",
            database = "colecoes" 
        )

        if conexao.is_connected():
            print("Conectado com sucesso!")
            return conexao
        return None

    except mysql.connector.Error as err:
        print(f"Falha na Conexao com o banco de dados: {err}")
        return None