from db.conexao import criar_conexao

# Criar uma nova tabela

def criar_tabela_livros_didaticos():
    conexao = criar_conexao()
    if conexao is None:
        raise RuntimeError("Não foi possível estabelecer conexão com o banco de dados.")
    cursor = None
    try:
        cursor = conexao.cursor()
        
        comando_criar_tabela = """
        CREATE TABLE IF NOT EXISTS livros_didaticos (
            id INT AUTO_INCREMENT PRIMARY KEY,
            titulo VARCHAR(255) NOT NULL,
            autor VARCHAR(255) NOT NULL,
            ano_publicacao INT,
            disciplina VARCHAR(100) NOT NULL,
            editora VARCHAR(255)
        );
        """
        
        cursor.execute(comando_criar_tabela)
        conexao.commit()
    finally:
        if cursor is not None:
            try:
                cursor.close()
            except Exception:
                pass
        try:
            conexao.close()
        except Exception:
            pass
        
from operacoes.inserir_dados import inserir_livro_didatico