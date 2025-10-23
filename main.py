import sys
import os

# Adiciona o diretório raiz ao PYTHONPATH
project_root = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, project_root)

from db.criar_banco import criar_banco
from tabelas.livros_didaticos import criar_tabela_livros_didaticos
from operacoes.inserir_dados import inserir_livro_didatico

# Primeiro, criar o banco de dados
if criar_banco():
    # Se o banco foi criado com sucesso, criar a tabela
    criar_tabela_livros_didaticos()
    
    # Inserir alguns livros didáticos de exemplo
    livros = [
        {
            "titulo": "Cruso Intensivo de MySQL",
            "autor": "Rick Silva",
            "ano_publicacao": 2023,
            "disciplina": "Banco de Dados",
            "editora": "Novatec"  # Este é opcional 
        }
    ]
    
for livro in livros:
        inserir_livro_didatico(
            titulo=livro["titulo"],
            autor=livro["autor"],
            ano_publicacao=livro["ano_publicacao"],
            disciplina=livro["disciplina"],
            editora=livro["editora"]
        )
else:
    print("Não foi possível criar o banco de dados. Verifique se o MySQL está instalado e rodando.")
