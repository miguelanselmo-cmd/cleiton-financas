import flet as ft
from src.view.cadastro_usuario import CadastroUsuarioView
from src.view.login_usuario_view import LoginUsuarioView
from src.view.categoria_view import CategoriaView

def main(pg:ft.Page):
    tela_cadastro = CadastroUsuarioView(pg)
    tela_login = LoginUsuarioView(pg)
    tela_categoria = CategoriaView(pg)
    

    def roteamento(e=None):
        pg.views.clear()
        if pg.route == "/cadastro":
            pg.views.append(tela_cadastro)
        elif pg.route == "/login":
            pg.views.append(tela_login)
        elif pg.route =="/categoria":
            pg.views.append(tela_categoria)

        pg.update()

    pg.on_route_change = roteamento
    roteamento()

    pg.views.append(tela_login)
    
ft.run(main)