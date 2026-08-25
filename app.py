import customtkinter as ctk

from PIL import Image

from database import (
    cadastrar_usuario,
    verificar_login,
    buscar_usuarios,
    buscar_usuario_por_id,
    editar_usuario,
    excluir_usuario
)


class App(ctk.CTk):

    def __init__(self):
        super().__init__()

        self.configuracoes_da_janela_principal()

        self.tela_de_login()

        # Enter do teclado faz login
        self.bind(
            "<Return>",
            lambda event: self.fazer_login()
        )

    # ==================================================
    # CONFIGURAÇÕES
    # ==================================================

    def configuracoes_da_janela_principal(self):

        self.geometry("700x400")

        self.title(
            "Sistema de Login"
        )

        self.resizable(
            False,
            False
        )

        self.grid_columnconfigure(
            0,
            weight=1
        )

        self.grid_columnconfigure(
            1,
            weight=1
        )

        self.grid_rowconfigure(
            0,
            weight=1
        )

    # ==================================================
    # TELA DE LOGIN
    # ==================================================

    def tela_de_login(self):

        # Frame esquerdo
        self.frame_esquerdo = ctk.CTkFrame(
            self
        )

        self.frame_esquerdo.grid(
            row=0,
            column=0,
            sticky="nsew"
        )

        # Frame direito
        self.frame_direito = ctk.CTkFrame(
            self
        )

        self.frame_direito.grid(
            row=0,
            column=1,
            sticky="nsew"
        )

        # Imagem
        self.img = ctk.CTkImage(
            light_image=Image.open(
                "Enter OTP-amico.png"
            ),
            size=(250, 250)
        )

        self.lb_img = ctk.CTkLabel(
            self.frame_esquerdo,
            text="",
            image=self.img
        )

        self.lb_img.pack(
            padx=50,
            pady=75
        )

        # Título
        self.lb_titulo = ctk.CTkLabel(
            self.frame_direito,
            text="Sistema de Login",
            font=("Arial", 24, "bold")
        )

        self.lb_titulo.pack(
            pady=(60, 30)
        )

        # Usuário
        self.entry_usuario = ctk.CTkEntry(
            self.frame_direito,
            width=250,
            placeholder_text="Usuário"
        )

        self.entry_usuario.pack(
            pady=10
        )

        # Senha
        self.entry_senha = ctk.CTkEntry(
            self.frame_direito,
            width=250,
            placeholder_text="Senha",
            show="*"
        )

        self.entry_senha.pack(
            pady=10
        )

        # Frame dos botões
        self.frame_botoes = ctk.CTkFrame(
            self.frame_direito,
            fg_color="transparent"
        )

        self.frame_botoes.pack(
            pady=20
        )

        # Entrar
        self.btn_login = ctk.CTkButton(
            self.frame_botoes,
            text="Entrar",
            width=120,
            height=40,
            command=self.fazer_login
        )

        self.btn_login.grid(
            row=0,
            column=0,
            padx=5
        )

        # Cadastrar
        self.btn_cadastrar = ctk.CTkButton(
            self.frame_botoes,
            text="Cadastrar",
            width=120,
            height=40,
            command=self.tela_cadastro
        )

        self.btn_cadastrar.grid(
            row=0,
            column=1,
            padx=5
        )

        # Resultado
        self.lb_resultado = ctk.CTkLabel(
            self.frame_direito,
            text=""
        )

        self.lb_resultado.pack(
            pady=5
        )

    # ==================================================
    # LOGIN
    # ==================================================

    def fazer_login(self):

        usuario = self.entry_usuario.get()

        senha = self.entry_senha.get()

        resultado = verificar_login(
            usuario,
            senha
        )

        if resultado:

            usuario_logado, tipo_usuario = resultado

            self.entry_usuario.delete(
                0,
                "end"
            )

            self.entry_senha.delete(
                0,
                "end"
            )

            if tipo_usuario == "admin":

                self.tela_admin()

            else:

                self.tela_principal()

        else:

            self.lb_resultado.configure(
                text="Usuário ou senha incorretos!",
                text_color="red"
            )

    # ==================================================
    # CADASTRO
    # ==================================================

    def tela_cadastro(self):

        self.frame_esquerdo.grid_forget()

        self.frame_direito.grid_forget()

        self.frame_cadastro = ctk.CTkFrame(
            self
        )

        self.frame_cadastro.pack(
            fill="both",
            expand=True
        )

        self.lb_titulo_cadastro = ctk.CTkLabel(
            self.frame_cadastro,
            text="Criar uma conta",
            font=("Arial", 28, "bold")
        )

        self.lb_titulo_cadastro.pack(
            pady=(50, 30)
        )

        self.entry_cadastro_usuario = ctk.CTkEntry(
            self.frame_cadastro,
            width=300,
            placeholder_text="Escolha um usuário"
        )

        self.entry_cadastro_usuario.pack(
            pady=10
        )

        self.entry_cadastro_senha = ctk.CTkEntry(
            self.frame_cadastro,
            width=300,
            placeholder_text="Digite uma senha",
            show="*"
        )

        self.entry_cadastro_senha.pack(
            pady=10
        )

        self.entry_confirmar_senha = ctk.CTkEntry(
            self.frame_cadastro,
            width=300,
            placeholder_text="Confirme sua senha",
            show="*"
        )

        self.entry_confirmar_senha.pack(
            pady=10
        )

        self.btn_confirmar_cadastro = ctk.CTkButton(
            self.frame_cadastro,
            text="Criar conta",
            width=300,
            height=40,
            command=self.cadastrar
        )

        self.btn_confirmar_cadastro.pack(
            pady=20
        )

        self.btn_voltar = ctk.CTkButton(
            self.frame_cadastro,
            text="Voltar",
            width=150,
            command=self.voltar_login_cadastro
        )

        self.btn_voltar.pack(
            pady=5
        )

        self.lb_cadastro_resultado = ctk.CTkLabel(
            self.frame_cadastro,
            text=""
        )

        self.lb_cadastro_resultado.pack(
            pady=5
        )

    # ==================================================
    # CADASTRAR
    # ==================================================

    def cadastrar(self):

        usuario = self.entry_cadastro_usuario.get()

        senha = self.entry_cadastro_senha.get()

        confirmar_senha = self.entry_confirmar_senha.get()

        if usuario == "" or senha == "":

            self.lb_cadastro_resultado.configure(
                text="Preencha todos os campos!",
                text_color="red"
            )

            return

        if senha != confirmar_senha:

            self.lb_cadastro_resultado.configure(
                text="As senhas não são iguais!",
                text_color="red"
            )

            return

        resultado = cadastrar_usuario(
            usuario,
            senha
        )

        if resultado:

            self.lb_cadastro_resultado.configure(
                text="Conta criada com sucesso!",
                text_color="green"
            )

            self.entry_cadastro_usuario.delete(
                0,
                "end"
            )

            self.entry_cadastro_senha.delete(
                0,
                "end"
            )

            self.entry_confirmar_senha.delete(
                0,
                "end"
            )

        else:

            self.lb_cadastro_resultado.configure(
                text="Esse usuário já existe!",
                text_color="red"
            )

    # ==================================================
    # VOLTAR DO CADASTRO
    # ==================================================

    def voltar_login_cadastro(self):

        self.frame_cadastro.destroy()

        self.tela_de_login()

    # ==================================================
    # TELA PRINCIPAL
    # ==================================================

    def tela_principal(self):

        self.frame_esquerdo.grid_forget()

        self.frame_direito.grid_forget()

        self.frame_principal = ctk.CTkFrame(
            self
        )

        self.frame_principal.pack(
            fill="both",
            expand=True
        )

        self.lb_bem_vindo = ctk.CTkLabel(
            self.frame_principal,
            text="Bem-vindo ao sistema!",
            font=("Arial", 28, "bold")
        )

        self.lb_bem_vindo.pack(
            pady=(100, 20)
        )

        self.lb_info = ctk.CTkLabel(
            self.frame_principal,
            text="Login realizado com sucesso."
        )

        self.lb_info.pack(
            pady=10
        )

        self.btn_voltar_principal = ctk.CTkButton(
            self.frame_principal,
            text="Voltar",
            width=150,
            height=40,
            command=self.voltar_login
        )

        self.btn_voltar_principal.pack(
            pady=20
        )

    # ==================================================
    # PAINEL ADMIN
    # ==================================================

    def tela_admin(self):

        self.frame_esquerdo.grid_forget()

        self.frame_direito.grid_forget()

        self.frame_admin = ctk.CTkFrame(
            self
        )

        self.frame_admin.pack(
            fill="both",
            expand=True
        )

        self.lb_titulo_admin = ctk.CTkLabel(
            self.frame_admin,
            text="Painel Administrativo",
            font=("Arial", 28, "bold")
        )

        self.lb_titulo_admin.pack(
            pady=(25, 10)
        )

        self.lb_usuarios = ctk.CTkLabel(
            self.frame_admin,
            text="Gerenciar usuários",
            font=("Arial", 18, "bold")
        )

        self.lb_usuarios.pack(
            pady=(5, 10)
        )

        self.frame_lista = ctk.CTkScrollableFrame(
            self.frame_admin,
            width=620,
            height=210
        )

        self.frame_lista.pack(
            pady=5
        )

        # Cabeçalho ID
        ctk.CTkLabel(
            self.frame_lista,
            text="ID",
            width=50,
            font=("Arial", 14, "bold")
        ).grid(
            row=0,
            column=0,
            padx=5,
            pady=5
        )

        # Cabeçalho usuário
        ctk.CTkLabel(
            self.frame_lista,
            text="Usuário",
            width=130,
            font=("Arial", 14, "bold")
        ).grid(
            row=0,
            column=1,
            padx=5,
            pady=5
        )

        # Cabeçalho tipo
        ctk.CTkLabel(
            self.frame_lista,
            text="Tipo",
            width=90,
            font=("Arial", 14, "bold")
        ).grid(
            row=0,
            column=2,
            padx=5,
            pady=5
        )

        # Cabeçalho editar
        ctk.CTkLabel(
            self.frame_lista,
            text="Editar",
            width=90,
            font=("Arial", 14, "bold")
        ).grid(
            row=0,
            column=3,
            padx=5,
            pady=5
        )

        # Cabeçalho excluir
        ctk.CTkLabel(
            self.frame_lista,
            text="Excluir",
            width=90,
            font=("Arial", 14, "bold")
        ).grid(
            row=0,
            column=4,
            padx=5,
            pady=5
        )

        # Busca usuários
        usuarios = buscar_usuarios()

        # Mostra usuários
        for linha, usuario in enumerate(
            usuarios,
            start=1
        ):

            id_usuario = usuario[0]

            nome_usuario = usuario[1]

            tipo_usuario = usuario[2]

            # ID
            ctk.CTkLabel(
                self.frame_lista,
                text=str(id_usuario),
                width=50
            ).grid(
                row=linha,
                column=0,
                padx=5,
                pady=5
            )

            # Usuário
            ctk.CTkLabel(
                self.frame_lista,
                text=nome_usuario,
                width=130
            ).grid(
                row=linha,
                column=1,
                padx=5,
                pady=5
            )

            # Tipo
            ctk.CTkLabel(
                self.frame_lista,
                text=tipo_usuario,
                width=90
            ).grid(
                row=linha,
                column=2,
                padx=5,
                pady=5
            )

            # Admin protegido
            if nome_usuario == "admin":

                ctk.CTkLabel(
                    self.frame_lista,
                    text="Protegido",
                    width=190
                ).grid(
                    row=linha,
                    column=3,
                    columnspan=2,
                    padx=5,
                    pady=5
                )

            else:

                # Botão editar
                ctk.CTkButton(
                    self.frame_lista,
                    text="Editar",
                    width=90,
                    height=30,
                    command=lambda id_user=id_usuario:
                    self.tela_editar_usuario(id_user)
                ).grid(
                    row=linha,
                    column=3,
                    padx=5,
                    pady=5
                )

                # Botão excluir
                ctk.CTkButton(
                    self.frame_lista,
                    text="Excluir",
                    width=90,
                    height=30,
                    command=lambda id_user=id_usuario:
                    self.confirmar_exclusao(id_user)
                ).grid(
                    row=linha,
                    column=4,
                    padx=5,
                    pady=5
                )

        # Botão voltar
        self.btn_voltar_admin = ctk.CTkButton(
            self.frame_admin,
            text="Voltar",
            width=150,
            height=40,
            command=self.voltar_admin
        )

        self.btn_voltar_admin.pack(
            pady=10
        )

    # ==================================================
    # EDITAR USUÁRIO
    # ==================================================

    def tela_editar_usuario(self, id_usuario):

        usuario = buscar_usuario_por_id(
            id_usuario
        )

        if not usuario:
            return

        nome_atual = usuario[1]

        senha_atual = usuario[2]

        self.janela_edicao = ctk.CTkToplevel(
            self
        )

        self.janela_edicao.geometry(
            "400x350"
        )

        self.janela_edicao.title(
            "Editar usuário"
        )

        self.janela_edicao.resizable(
            False,
            False
        )

        # Título
        ctk.CTkLabel(
            self.janela_edicao,
            text="Editar usuário",
            font=("Arial", 24, "bold")
        ).pack(
            pady=(30, 20)
        )

        # Usuário
        ctk.CTkLabel(
            self.janela_edicao,
            text="Usuário"
        ).pack(
            pady=(5, 2)
        )

        self.entry_editar_usuario = ctk.CTkEntry(
            self.janela_edicao,
            width=280
        )

        self.entry_editar_usuario.pack(
            pady=5
        )

        self.entry_editar_usuario.insert(
            0,
            nome_atual
        )

        # Senha
        ctk.CTkLabel(
            self.janela_edicao,
            text="Nova senha"
        ).pack(
            pady=(10, 2)
        )

        self.entry_editar_senha = ctk.CTkEntry(
            self.janela_edicao,
            width=280,
            show="*"
        )

        self.entry_editar_senha.pack(
            pady=5
        )

        self.entry_editar_senha.insert(
            0,
            senha_atual
        )

        # Mensagem
        self.lb_editar_resultado = ctk.CTkLabel(
            self.janela_edicao,
            text=""
        )

        self.lb_editar_resultado.pack(
            pady=5
        )

        # Salvar
        ctk.CTkButton(
            self.janela_edicao,
            text="Salvar alterações",
            width=200,
            height=35,
            command=lambda:
            self.salvar_edicao(id_usuario)
        ).pack(
            pady=10
        )

        # Cancelar
        ctk.CTkButton(
            self.janela_edicao,
            text="Cancelar",
            width=150,
            command=self.janela_edicao.destroy
        ).pack(
            pady=5
        )

    # ==================================================
    # SALVAR EDIÇÃO
    # ==================================================

    def salvar_edicao(self, id_usuario):

        novo_usuario = self.entry_editar_usuario.get()

        nova_senha = self.entry_editar_senha.get()

        if novo_usuario == "" or nova_senha == "":

            self.lb_editar_resultado.configure(
                text="Preencha todos os campos!",
                text_color="red"
            )

            return

        resultado = editar_usuario(
            id_usuario,
            novo_usuario,
            nova_senha
        )

        if resultado:

            self.janela_edicao.destroy()

            self.frame_admin.destroy()

            self.tela_admin()

        else:

            self.lb_editar_resultado.configure(
                text="Esse usuário já existe!",
                text_color="red"
            )

    # ==================================================
    # CONFIRMAR EXCLUSÃO
    # ==================================================

    def confirmar_exclusao(self, id_usuario):

        resposta = ctk.CTkInputDialog(
            text="Digite SIM para confirmar a exclusão:",
            title="Confirmar exclusão"
        )

        confirmacao = resposta.get_input()

        if confirmacao == "SIM":

            resultado = excluir_usuario(
                id_usuario
            )

            if resultado:

                self.frame_admin.destroy()

                self.tela_admin()

    # ==================================================
    # VOLTAR DO USUÁRIO
    # ==================================================

    def voltar_login(self):

        self.frame_principal.destroy()

        self.tela_de_login()

    # ==================================================
    # VOLTAR DO ADMIN
    # ==================================================

    def voltar_admin(self):

        self.frame_admin.destroy()

        self.tela_de_login()


if __name__ == "__main__":

    app = App()

    app.mainloop()