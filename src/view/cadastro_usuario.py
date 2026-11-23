import flet as ft
from src.model.usuario_model import Usuario

class CadastroUsuarioView(ft.View):
    def __init__(self,pg:ft.Page):
        super().__init__()

        self.bgcolor ="#381E38"
        self.vertical_alignment = ft.MainAxisAlignment.CENTER
        self.horizontal_alignment = ft.CrossAxisAlignment.CENTER

        self.route= "/cadastro"
        
        pg.window.width = 800
        pg.window.height = 550
        pg.title = "Cadastro do Usuário"
        
        
        title = ft.Text(value="Faça seu Cadastro aqui",
                        size=25,
                        color="#EDE8E2")

        self.campo_usuario = ft.TextField(label="Usuário",
                                     color="#EDE8E2",
                                     label_style=ft.TextStyle(color="#EDE8E2"),
                                     border_color="#EDE8E2",
                                     focused_border_color="#B5945B",
                                     border_width=3,
                                     border_radius=50)
        self.campo_senha = ft.TextField(label="Senha",
                                   password=True, can_reveal_password=True,
                                   color="#EDE8E2",
                                   label_style=ft.TextStyle(color="#EDE8E2"),
                                   border_color="#EDE8E2",
                                   focused_border_color="#B5945B",
                                   border_width=3,
                                   border_radius=50)
        btn_cadastrar=ft.Button(content="CADASTRAR",
                                width=300,
                                bgcolor="#B5945B",
                                color="#381E38",
                                on_click=self.cadastrar)
        btn_voltar = ft.Button(content="VOLTE PARA O LOGIN",
                               width=300,
                               bgcolor="#B5945B",
                               color="#381E38",
                               on_click=self.ir_para_login)

        
        self.controls = [title,
                         self.campo_usuario,
                         self.campo_senha,
                         btn_cadastrar,
                         btn_voltar]

    def cadastrar(self):
        usuario = self.campo_usuario.value
        senha = self.campo_senha.value

        if usuario == "" or senha == "":
            self.page.show_dialog(ft.SnackBar(content="Preencha os campos para continuar!",
                                                                      bgcolor="#dfaccb"))
            return

        resultado = Usuario().cadastrar(usuario,senha)
        if resultado == True:
            self.page.show_dialog(ft.SnackBar(content="Cadastro efetuado com sucesso!",
                                              bgcolor="#12a102"))
        else:
            self.page.show_dialog(ft.SnackBar(content="Erro ao cadastrar. Entre em contato com o administrador!",
                                                          bgcolor="#a10202"))

        Usuario().cadastrar(usuario,senha)


    async def ir_para_login(self):
        await self.page.push_route("/login")
