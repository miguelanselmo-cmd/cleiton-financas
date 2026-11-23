import flet as ft


class PrincipalView(ft.View):
    def __init__(self,pg:ft.Page):
        super().__init__()

        self.bgcolor ="#381E38"
        self.vertical_alignment = ft.MainAxisAlignment.CENTER
        self.horizontal_alignment = ft.CrossAxisAlignment.CENTER

        self.route= "/principal"

        dados_usuario = pg.session.store.get("usuario_logado")
        
        pg.window.width = 800
        pg.window.height = 550
        pg.title = "Principal"
        
        
        title = ft.Text(value=f"Sejá Bem-Vindo {dados_usuario}",
                        size=25,
                        color="#EDE8E2")
        txt = ft.Text(value="O que você deseja fazer agora?",
                      size=15,
                      color="#B5945B")

        self.controls = [title,
                         txt]
