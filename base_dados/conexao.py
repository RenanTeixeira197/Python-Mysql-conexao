import mysql.connector

def criar_conexao(host, usuario, senha, banco_dados):
    """Cria e retorna uma conexão com o banco de dados MySQL."""
    conexao = mysql.connector.connect(
        host=host,
        user=usuario,
        password=senha,
        database=banco_dados
    )
    return conexao

def fechar_conexao(conexao):
    """Fecha a conexão com o banco de dados MySQL."""
    if conexao.is_connected():
        conexao.close()
        
        
def executar_query(conexao, query, parametros=None):
    """Executa uma query no banco de dados MySQL."""
    cursor = conexao.cursor()
    cursor.execute(query, parametros or ())
    conexao.commit()
    return cursor.fetchall()
    cursor.close()