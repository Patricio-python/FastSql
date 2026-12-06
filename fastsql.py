import sqlite3

db_filename="Nome_do_Banco_de_Dados" #moude pelo nome do seu banco de dados

#OBSERVAÇÃO
#Se estiver usando Mysql mude nas queries "?" por "%s"

def insert(tabela:str, colunas:str,values:tuple):
    ('Exemplo: para uma Tabela Cliente com nome e Spbrenome \nInsert("Cliente",("nome", "sobrenome"),("João", "Silva"))')
    #Abre a conexão com o banco de dados
    conn = sqlite3.connect(db_filename)
    cursor = conn.cursor()

    colunas_str=", ".join(colunas)
    placeholders = ", ".join(["?"] * len(values))

    query = f"INSERT INTO {tabela} ({colunas_str}) VALUES ({placeholders})"
    #Tenta inserir os valores no banco de dados e retorna informação que cliente foi cadastrado
    try:
        cursor.execute(query,values)
        conn.commit()
        return f"Cadastro de {tabela} concluido com sucesso"

    #Se falhar é realizado um rollback para segurança e retorna informação sobre o erro
    except Exception as e:
        conn.rollback()
        return f"Erro ao adicionar {tabela}\nErro: {e}"

    #Finaliza com o fechamento da conexão com o banco de dados
    finally:
        conn.close()

def select(tabela:str,colunas:str,id:int):
    ('Exemplo: select("Cliente", ("idCliente, nome, sobrenome, cpf, telefone"), 1)')
    
    #Abre a conexão com o banco de dados
    conn = sqlite3.connect(db_filename)
    cursor = conn.cursor()
    
    ID=f"id{tabela}"
    query = f"SELECT {colunas} FROM {tabela} WHERE {ID}=?"
    values = (id,)
    #Tenta inserir os valores no banco de dados e retorna informação que cliente foi cadastrado
    try:
        cursor.execute(query,values)
        dados=cursor.fetchone()
        return dados
    
    #Se falhar é realizado um rollback para segurança e retorna informação sobre o erro
    except Exception as e:
        conn.rollback()
        return f"Erro ao Procurar {tabela}\nErro: {e}"
    
    #Finaliza com o fechamento da conexão com o banco de dados
    finally:
        conn.close()

def list_all(tabela:str,colunas:str):
    ('Exemplo para busca completa: list("Cliente","*") ou para buscar campos especificos list("Cliente","nome,sobrenome")')
    #Abre a conexão com o banco de dados
    conn = sqlite3.connect(db_filename)
    cursor = conn.cursor()
    
    ID=f"id{tabela}"
    query = f"SELECT {colunas} FROM {tabela}"
    #Tenta inserir os valores no banco de dados e retorna informação que cliente foi cadastrado
    try:
        cursor.execute(query)
        dados=cursor.fetchall()
        return dados
    
    #Se falhar é realizado um rollback para segurança e retorna informação sobre o erro
    except Exception as e:
        conn.rollback()
        return f"Erro ao Procurar {tabela}\nErro: {e}"
    
    #Finaliza com o fechamento da conexão com o banco de dados
    finally:
        conn.close()    

def update(tabela: str, colunas: tuple, values: tuple, id: int):
    """Exemplo: update("Cliente", ("nome", "sobrenome"), ("Enzo", "Silva"), 2)"""
    conn = sqlite3.connect(db_filename)
    cursor = conn.cursor()

    sets = ", ".join([f"{col} = ?" for col in colunas])
    ID = f"id{tabela}"
    query = f"UPDATE {tabela} SET {sets} WHERE {ID} = ?"
    
    # Junta os valores das colunas com o ID no final
    parametros = tuple(values) + (id,)

    try:
        cursor.execute(query, parametros)
        conn.commit()
        return f"Cadastro de {tabela} atualizado com sucesso"
    except Exception as e:
        conn.rollback()
        return f"Erro ao atualizar {tabela}\nErro: {e}"
    finally:
        conn.close()

def delete(tabela,id):
    ('Exemplo: delete("Cliente",4)')

    #Abre a conexão com o banco de dados
    conn = sqlite3.connect(db_filename)
    cursor = conn.cursor()
    
    ID=f"id{tabela}"

    query = f"DELETE FROM {tabela} WHERE {ID}=?"
    values = (id,)
    #Tenta inserir os valores no banco de dados e retorna informação que cliente foi cadastrado
    
    try:
        cursor.execute(query,values)
        conn.commit()
        return f"Dados de {tabela} com ID: {id} foram Deletados com sucesso"
    
    #Se falhar é realizado um rollback para segurança e retorna informação sobre o erro
    except Exception as e:
        conn.rollback()
        return f"Erro ao deletar de {tabela}\nErro: {e}"
    
    #Finaliza com o fechamento da conexão com o banco de dados
    finally:
        conn.close()