# Inserir dados no banco de dados MySQL

from base_dados.conexao import criar_conexao, fechar_conexao, executar_query

def inserir_dados(host, usuario, senha, banco_dados, tabela, dados):
    