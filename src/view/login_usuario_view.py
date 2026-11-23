import flet as ft
from src.model.usuario_model import Usuario


class LoginUsuarioView(ft.View):
    def __init__(self,pg:ft.Page):
        super().__init__()

        self.bgcolor ="#381E38"
        self.vertical_alignment = ft.MainAxisAlignment.CENTER
        self.horizontal_alignment = ft.CrossAxisAlignment.CENTER

        self.route = "/login"
        
        
        pg.window.width = 800
        pg.window.height = 550
        pg.title = "Tela de login"

        title = ft.Text(value="Faça seu LOGIN aqui",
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
        btn_logar=ft.Button(content="LOGAR",
                                        width=280,
                                        bgcolor="#B5945B",
                                        color="#381E38",
                                        on_click=self.verificar)

        pergunta = ft.Text("Sua primeira vez aqui?",
                           color="#EDE8E2")

        btn_cadastrar = ft.GestureDetector(content=ft.Text("Criar uma conta.", color="#B5945B"),
                                                mouse_cursor=ft.MouseCursor.CLICK,
                                                on_tap=self.ir_para_cadastrar)

        linha_cadastrar=ft.Row(
             controls=[pergunta,
                       btn_cadastrar],
                       alignment="center")
        
        self.controls = [title,
                        self.campo_usuario,
                        self.campo_senha,
                        btn_logar,
                        linha_cadastrar]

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
                self.page.session.store.set("usuario_logado",resultado.get("login"))

                self.page.navigate("/principal")                
                
            else:
                self.page.show_dialog(ft.SnackBar(content="Erro ao logar. Tente cadastrar um novo usuário!",
                                                                  bgcolor="#a10202"))
        
            Usuario().verificar(usuario,senha)
        
        
    async def ir_para_cadastrar(self):
        await self.page.push_route("/cadastro")

    async def ir_para_categoria(self):
         await self.page.push_route("/categoria")
