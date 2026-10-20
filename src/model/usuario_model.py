from src.database.conexao import Conexao

class Usuario:
    def __init__(self):
        pass

    @staticmethod
    def cadastrar(id_login:str, senha:str) -> bool:
        conexao, cursor = Conexao().conectar()
        
        if conexao == None:
            print("Erro ao tentar conectar!")
            return False

        try:
            cursor.execute("""
                        INSERT INTO tb_usuarios(id_login, senha)
                        VALUES (%s, %s)
                        """,
                        [id_login,senha])
            conexao.commit()
            conexao.close()

            return True
        except Exception as erro:
            print(f"ERRO AO INSERIR: {erro}")
            return False

    @staticmethod
    def verificar(id_login:str, senha:str) -> dict:
        conexao, cursor = Conexao().conectar()

        if conexao == None:
            print(f"Erro ao verificar!")
            return None

        try:
            cursor.execute("""
                            SELECT id_login, senha FROM tb_usuarios
                            WHERE id_login = %s
                            AND senha = %s
                            """,[id_login, senha])
            
            resultado = cursor.fetchone()
            conexao.close()

            return resultado
        except Exception as erro:
            print(f"ERRO: {erro}")