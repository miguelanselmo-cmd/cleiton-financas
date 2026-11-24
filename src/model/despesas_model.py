from src.database.conexao import Conexao

class Despesa:
    def __init__(self):
        pass

    @staticmethod
    def adicionar(login:str, id_categoria:int, data:str, hora:int, descricao:str, valor:int) -> int:
            conexao, cursor = Conexao().conectar()
            
            if not conexao:
                print("Erro ao tentar conectar na tb_despesas!")
                return None
    
            try:
                cursor.execute("""
                            INSERT INTO tb_despesas(id_categoria, login, data, hora, descricao, valor)
                            VALUES (%s, %s,%s, %s, %s, %s);
                            """,
                            [id_categoria,login, data, hora, descricao, valor])
                id_despesa=cursor.lastrowid
                conexao.commit()
                conexao.close()
    
                return id_despesa
            except Exception as erro:
                print(f"ERRO AO ADICIONAR: {erro}")
                return None


    @staticmethod
    def excluir(id_despesa:int) -> bool:
        conexao, cursor = Conexao().conectar()
        if not conexao:
            print("Erro ao conectar")

        try:  
            cursor.execute("""
                            DELETE FROM tb_despesas
                            WHERE id_despesa = %s;                    
                            """,
                            [id_despesa])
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
                            SELECT
                                tb_despesas.id_despesa,
                                tb_despesas.id_categoria,
                                tb_categorias.tipo AS tipo,
                                COALESCE(tb_despesas.login, tb_categorias.login) AS login,
                                DATE_FORMAT(tb_despesas.data, '%d/%m/%Y') AS data,
                                tb_despesas.hora,
                                tb_despesas.descricao,
                                tb_despesas.valor
                                FROM tb_despesas
                                INNER JOIN tb_categorias
                                ON tb_categorias.id_categoria = tb_despesas.id_categoria;
                            WHERE login = %s;
                            """,
                            [login])
            pegador = cursor.fetchall()
            conexao.close()
            return pegador
        except Exception as erro:
            print(f"Erro ao recuperar dados: {erro}")
            return None

    @staticmethod
    def pegar_por_categoria(login:str, id_categoria:str) -> list:
        conexao, cursor = Conexao().conectar()
        if not conexao:
            print("Erro ao conectar")
            return None
    
        try:
            cursor.execute("""
                                SELECT id_despesa, id_categoria, login FROM tb_despesas
                                WHERE login = %s
                                AND id_categoria = %s;
                                """,
                                [login, id_categoria])
            pegador = cursor.fetchall()
            conexao.close()
            return pegador
        except Exception as erro:
            print(f"Erro ao recuperar dados: {erro}")
            return None

    @staticmethod
    def alterar(id_despesa:int, login:str, id_categoria:int, data:str, hora:int, descricao:str, valor:int) -> bool:
            conexao, cursor = Conexao().conectar()
                
            if not conexao:
                print("Erro ao tentar alterar algo na tb_despesas!")
                return False
        
            try:
                cursor.execute("""
                                UPDATE tb_despesas SET 
                                id_categoria = %s,
                                descricao = %s,
                                valor = %s,
                                data = %s,
                                hora = %s
                                WHERE id_despesa = %s AND login = %s
                                """,
                                [id_categoria,descricao, valor, data, hora, id_despesa, login])
                conexao.commit()
                conexao.close()
        
                return True
            except Exception as erro:
                print(f"ERRO AO ALTERAR: {erro}")
                return False