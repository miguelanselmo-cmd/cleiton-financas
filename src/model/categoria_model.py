from src.database.conexao import Conexao

class Categoria:
    def __init__(self):
        pass

    @staticmethod
    def adicionar(id_login:str, tipo:str, id_categoria:int) -> bool:
            conexao, cursor = Conexao().conectar()
            
            if conexao == None:
                print("Erro ao tentar adicionar na tb_categorias!")
                return False
    
            try:
                cursor.execute("""
                            INSERT INTO tb_categorias(id_login, tipo, id_categoria)
                            VALUES (%s, %s, %s)
                            """,
                            [id_login,tipo,id_categoria])
                conexao.commit()
                conexao.close()
    
                return True
            except Exception as erro:
                print(f"ERRO AO ADICIONAR: {erro}")
                return False
    
    @staticmethod
    def verificar(id_login:str, tipo:str, id_categoria:int) -> dict:
            conexao, cursor = Conexao().conectar()
    
            if conexao == None:
                print(f"Erro ao verificar!")
                return None
    
            try:
                cursor.execute("""
                                SELECT id_login, tipo, id_categoria FROM tb_categorias
                                WHERE id_login = %s
                                AND tipo = %s
                                AND id_categoria = %s
                                """,[id_login, tipo, id_categoria])
                
                resultado = cursor.fetchall()
                conexao.close()
    
                return resultado
            except Exception as erro:
                print(f"ERRO: {erro}")