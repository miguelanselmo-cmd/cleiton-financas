import flet as ft
from src.model.usuario_model import Usuario

class CadastroUsuarioView(ft.View):
    def __init__(self,pg:ft.Page):
        super().__init__()


        self.vertical_alignment = ft.MainAxisAlignment.CENTER
        self.horizontal_alignment = ft.CrossAxisAlignment.CENTER
        
        pg.window.width = 800
        pg.window.height = 550
        pg.title = "Cadastro do Usuário"
        
        
        title = ft.Text(value="Faça seu Cadastro aqui",
                        size=25,
                        color="#2995d4")
        title2 = ft.Text(value="👇",
                                size=25,
                                color="#2995d4")

        self.campo_usuario = ft.TextField(label="Usuário",
                                     border_color="#2995d4",
                                     border_width=3)
        self.campo_senha = ft.TextField(label="Senha",
                                   password=True, can_reveal_password=True,
                                   border_color="#2995d4",
                                   border_width=3)
        btn_cadastrar=ft.Button(content="CADASTRAR",
                                width=280,
                                color="#984ae2",
                                on_click=self.cadastrar)
        btn_voltar = ft.Button(content="VOLTE PARA O LOGIN",
                               width=280,
                               color="#984ae2")

        
        self.controls = [title,
                         title2,
                         self.campo_usuario,
                         self.campo_senha,
                         btn_cadastrar,
                         btn_voltar]

    def cadastrar(self):
        usuario = self.campo_usuario.value
        senha = self.campo_senha.value

        Usuario().cadastrar(usuario,senha)
        
