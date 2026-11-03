import flet as ft

def main(page: ft.Page):
    # Configurações básicas da página
    page.title = "Criar Nova Conta"
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.bgcolor = ft.colors.WHITE  # Fundo claro como na imagem

    # Estilização dos campos de texto (Input)
    user_input = ft.TextField(
        label="Novo Usuário",
        label_style=ft.TextStyle(color=ft.colors.BLUE_700),
        border_color=ft.colors.BLUE_700,
        focused_border_color=ft.colors.BLUE_900,
        width=300,
        height=55,
        border_radius=8,
    )

    password_input = ft.TextField(
        label="Senha",
        label_style=ft.TextStyle(color=ft.colors.BLACK54),
        border_color=ft.colors.BLACK54,
        focused_border_color=ft.colors.BLUE_700,
        password=True,
        can_reveal_password=True,
        width=300,
        height=55,
        border_radius=8,
    )

    # Organização dos elementos em uma coluna centralizada
    registration_card = ft.Column(
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        spacing=20,
        controls=[
            ft.Text(
                "Criar Nova Conta", 
                size=22, 
                weight=ft.FontWeight.NORMAL, 
                color=ft.colors.BLACK
            ),
            ft.Text(
                "Preencha os dados abaixo", 
                size=16, 
                color=ft.colors.BLACK87
            ),
            ft.Container(height=10), # Espaçador
            user_input,
            password_input,
            ft.Container(height=10), # Espaçador
            ft.TextButton(
                text="Cadastrar",
                style=ft.ButtonStyle(color=ft.colors.BLUE_700),
                width=300,
            ),
            ft.TextButton(
                text="Voltar ao Login",
                style=ft.ButtonStyle(color=ft.colors.BLUE_700),
                width=300,
            ),
        ]
    )

    # Adiciona o container na tela
    page.add(registration_card)

# Executa a aplicação
ft.(target=main)
