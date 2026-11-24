import flet as ft
from src.view.cadastro_usuario import CadastroUsuarioView
from src.view.login_usuario_view import LoginUsuarioView
from src.view.categoria_view import CategoriaView
from src.view.despesas_view import DespesasView
from src.view.principal_view import PrincipalView
from src.view.visualizar_despesas import VisualizardespesasView
from src.view.despesa_por_categoria import DespesasPorCategoriaView

def main(pg:ft.Page):

    def navegacao(componente):
        item_clicado = componente.control.selected_index
        if item_clicado == 0:
            pg.navigate("/categoria")
        elif item_clicado == 1:
            pg.navigate("/despesas")
        elif item_clicado ==2:
            pg.navigate("/visualizardespesas")
        elif item_clicado == 3:
            pg.navigate("/despesasporcategoria")
        elif item_clicado == 4:
            pg.navigate("/login")
    barra_navegacao = ft.NavigationBar(
        bgcolor="#EDE8E2",
        indicator_color="#B5945B",
        destinations=[
            ft.NavigationBarDestination(
                icon=ft.Icon(ft.Icons.LIST, color="#381E38"),
                selected_icon=ft.Icon(ft.Icons.LIST, color="#381E38"),
                label="Categoria"
            ),
            ft.NavigationBarDestination(
                icon=ft.Icon(ft.Icons.FILTER_1, color="#381E38"),
                selected_icon=ft.Icon(ft.Icons.FILTER_1, color="#381E38"),
                label="Despesas"
            ),
            ft.NavigationBarDestination(
                icon=ft.Icon(ft.Icons.LIST_ALT_ROUNDED, color="#381E38"),
                selected_icon=ft.Icon(ft.Icons.LIST_ALT_ROUNDED, color="#381E38"),
                label="Visualizar Despesas"
            ),
            ft.NavigationBarDestination(
                            icon=ft.Icon(ft.Icons.LIST_ALT_ROUNDED, color="#381E38"),
                            selected_icon=ft.Icon(ft.Icons.LIST_ALT_ROUNDED, color="#381E38"),
                            label="despesasporcategoria"
                        ),
            ft.NavigationBarDestination(
                icon=ft.Icon(ft.Icons.EXIT_TO_APP, color="#381E38"),
                selected_icon=ft.Icon(ft.Icons.EXIT_TO_APP, color="#381E38"),
                label="Sair"
            )
        ],
        label_behavior=ft.NavigationBarLabelBehavior.ALWAYS_SHOW,
        on_change=navegacao,
        height=67
    )

    def roteamento(e=None):
        pg.views.clear()
        if pg.route == "/cadastro":
            tela_cadastro = CadastroUsuarioView(pg)
            pg.views.append(tela_cadastro)

        elif pg.route == "/login":
            tela_login = LoginUsuarioView(pg)
            pg.views.append(tela_login)

        elif pg.route =="/categoria":
            tela_categoria = CategoriaView(pg)
            tela_categoria.navigation_bar = barra_navegacao
            pg.views.append(tela_categoria)

        elif pg.route =="/despesas":
            tela_despesas = DespesasView(pg)
            tela_despesas.navigation_bar = barra_navegacao
            pg.views.append(tela_despesas)
            
        elif pg.route =="/principal":
            tela_principal = PrincipalView(pg)
            tela_principal.navigation_bar = barra_navegacao
            pg.views.append(tela_principal)

        elif pg.route =="/visualizardespesas":
            tela_visualizar_despesas = VisualizardespesasView(pg)
            tela_visualizar_despesas.navigation_bar = barra_navegacao
            pg.views.append(tela_visualizar_despesas)

        elif pg.route =="/despesasporcategoria":
                    tela_despesa_por_categoria = DespesasPorCategoriaView(pg)
                    tela_despesa_por_categoria.navigation_bar = barra_navegacao
                    pg.views.append(tela_despesa_por_categoria)

        pg.update()

    pg.on_route_change = roteamento
    roteamento()

    pg.navigate("/login")
    
ft.run(main)
