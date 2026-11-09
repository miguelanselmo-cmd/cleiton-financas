import flet as ft
from src.view.cadastro_usuario import CadastroUsuarioView
from src.view.login_usuario_view import LoginUsuarioView

def main(pg:ft.Page):
    tela_cadastro = CadastroUsuarioView(pg)
    tela_login = LoginUsuarioView(pg)
    

    def roteamento(e=None):
        pg.views.clear()
        if pg.route == "/cadastro":
            pg.views.append(tela_cadastro)
        elif pg.route == "/login":
            pg.views.append(tela_login)

        pg.update()

    pg.on_route_change = roteamento
    roteamento()

    pg.views.append(tela_cadastro)
    
ft.run(main)