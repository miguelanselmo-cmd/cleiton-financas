import flet as ft
from src.model.usuario_model import Usuario


class LoginUsuarioView(ft.View):
    def __init__(self,pg:ft.Page):
        super().__init__()


        self.vertical_alignment = ft.MainAxisAlignment.CENTER
        self.horizontal_alignment = ft.CrossAxisAlignment.CENTER

        self.route = "/login"
        
        pg.window.width = 800
        pg.window.height = 550
        pg.title = "Tela de login"

        title = ft.Text(value="Faça seu LOGIN aqui",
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
        btn_logar=ft.Button(content="LOGAR",
                                        width=280,
                                        color="#2995d4",
                                        on_click=self.verificar)
        btn_cadastrar = ft.Button(content="CADASTRAR",
                                       width=280,
                                       color="#2995d4",
                                       on_click=self.ir_para_cadastrar)
        
                
        self.controls = [title,
                        title2,
                        self.campo_usuario,
                        self.campo_senha,
                        btn_logar,
                        btn_cadastrar]

    async def verificar(self):
            usuario = self.campo_usuario.value
            senha = self.campo_senha.value
        
            if usuario == "" or senha == "":
                self.page.show_dialog(ft.SnackBar(content="Preencha os campos para continuar!",
                                                                              bgcolor="#dfaccb"))
                return
        
            resultado = Usuario().verificar(usuario,senha)
            if resultado:
                self.page.show_dialog(ft.SnackBar(content="Sucesso ao LOGAR!",
                                                      bgcolor="#12a102"))
                await self.ir_para_categoria()
                
            else:
                self.page.show_dialog(ft.SnackBar(content="Erro ao logar. Tente cadastrar um novo usuário!",
                                                                  bgcolor="#a10202"))
        
            Usuario().verificar(usuario,senha)
        
        
    async def ir_para_cadastrar(self):
        await self.page.push_route("/cadastro")

    async def ir_para_categoria(self):
         await self.page.push_route("/categoria")

        