from db.conexao import criar_conexao

def inserir_livro_didatico(titulo, autor, ano_publicacao, disciplina, editora=None):
    conexao = criar_conexao()
    if conexao:
        cursor = conexao.cursor()
        try:
            comando = """
            INSERT INTO livros_didaticos 
            (titulo, autor, ano_publicacao, disciplina, editora) 
            VALUES (%s, %s, %s, %s, %s)
            """
            valores = (titulo, autor, ano_publicacao, disciplina, editora)
            cursor.execute(comando, valores)
            conexao.commit()
            print(f"Livro '{titulo}' inserido com sucesso!")
            return True
        except Exception as e:
            print(f"Erro ao inserir livro: {e}")
            return False
        finally:
            cursor.close()
            conexao.close()
    return False

