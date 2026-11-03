import flet as ft
from src.view.cadastro_usuario import CadastroUsuarioView

def main(pg:ft.Page):
    tela_cadastro_usuario = CadastroUsuarioView(pg)
    pg.views.append(tela_cadastro_usuario)

    
ft.run(main)