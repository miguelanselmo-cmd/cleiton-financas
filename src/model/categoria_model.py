from src.database.conexao import Conexao

class Categoria:
    def __init__(self):
        pass

    @staticmethod
    def adicionar(login:str, id_categoria:int) -> int:
            conexao, cursor = Conexao().conectar()
            
            if conexao == None:
                print("Erro ao tentar conectar na tb_categorias!")
                return None
    
            try:
                cursor.execute("""
                            INSERT INTO tb_categorias(tipo, login)
                            VALUES (%s, %s);
                            """,
                            [id_categoria,login])
                id_categoria=cursor.lastrowid
                conexao.commit()
                conexao.close()
    
                return id_categoria
            except Exception as erro:
                print(f"ERRO AO ADICIONAR: {erro}")
                return None


    @staticmethod
    def excluir(id_categoria:int) -> bool:
        conexao, cursor = Conexao().conectar()
        if not conexao:
            print("Erro ao conectar")

        try:  
            cursor.execute("""
                            DELETE FROM tb_categorias
                            WHERE id_categoria = %s;                    
                            """,
                            [id_categoria])
            conexao.commit()
            conexao.close()
            return True
        except Exception as erro:
            print(f"Erro ao excluir: {erro}")
            return False

    @staticmethod
    def pegar(login:str) -> list:
        conexao, cursor = Conexao().conectar()
        if not conexao:
            print("Erro ao conectar")
            return None

        try:
            cursor.execute("""
                            SELECT id_categoria, login, tipo FROM tb_categorias
                            WHERE login = %s;
                            """,
                            [login])
            pegador = cursor.fetchall()
            conexao.close()
            return pegador
        except Exception as erro:
            print(f"Erro ao recuperar dados: {erro}")
            return None