import flet as ft

class LoginUsuarioView(ft.View):
    def __init__(self,pg:ft.Page):
        super().__init__()


        self.vertical_alignment = ft.MainAxisAlignment.CENTER
        self.horizontal_alignment = ft.CrossAxisAlignment.CENTER

        self.route = "/login"
        
        pg.window.width = 800
        pg.window.height = 550
        pg.title = "Tela de login"

        title = ft.Text(value="Faz o login carambolas",
                        size=50)

        self.controls=[title]