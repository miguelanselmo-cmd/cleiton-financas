import flet as ft
from src.view.cadastro_usuario import CadastroUsuarioView
from src.view.login_usuario_view import LoginUsuarioView
from src.view.categoria_view import CategoriaView
from src.view.despesas_view import DespesasView

def main(pg:ft.Page):

    def navegar(componente):
        item_clicado = componente.control.selected_index
        if item_clicado == 0:
            pg.navigate("/categoria")
        elif item_clicado == 1:
            pg.navigate("/despesas")
        elif item_clicado == 2:
            pg.navigate("/login")
        
    barra_navegacao = ft.NavigationBar(destinations=[ft.NavigationBarDestination(icon=ft.Icons.LIST, label="Categoria"),
                                                    ft.NavigationBarDestination(icon=ft.Icons.FILTER_1, label="Todas as Despesas"), 
                                                    ft.NavigationBarDestination(icon=ft.Icons.EXIT_TO_APP, label="Sair")],
                                                    on_change=navegar)



    tela_cadastro = CadastroUsuarioView(pg)
    tela_login = LoginUsuarioView(pg)
    tela_login.navigation_bar = barra_navegacao
    tela_categoria = CategoriaView(pg)
    tela_categoria.navigation_bar = barra_navegacao
    tela_despesas = DespesasView(pg)
    tela_despesas.navigation_bar = barra_navegacao
    

    def roteamento(e=None):
        pg.views.clear()
        if pg.route == "/cadastro":
            pg.views.append(tela_cadastro)
        elif pg.route == "/login":
            pg.views.append(tela_login)
        elif pg.route =="/categoria":
            pg.views.append(tela_categoria)
        elif pg.route =="/despesas":
             pg.views.append(tela_despesas)

        pg.update()

    pg.on_route_change = roteamento
    roteamento()

    pg.views.append(tela_login)
    
ft.run(main)