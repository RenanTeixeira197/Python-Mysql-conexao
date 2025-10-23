# Função para criar o banco de dados
import mysql.connector

def criar_banco():
    try:
        # Primeiro conecta sem especificar o banco de dados
        conexao = mysql.connector.connect(
            host = "localhost",
            user = "root",
            password = ""
        )

        if conexao.is_connected():
            cursor = conexao.cursor()
            cursor.execute("CREATE DATABASE IF NOT EXISTS colecoes")
            print("Banco de dados 'colecoes' criado ou já existente!")
            cursor.close()
            conexao.close()
            return True
            
    except mysql.connector.Error as err:
        print(f"Erro ao criar o banco de dados: {err}")
        return False