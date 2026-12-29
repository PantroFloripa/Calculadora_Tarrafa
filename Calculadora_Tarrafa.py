import math
import webbrowser
import customtkinter as ctk

# Configuração global do visual moderno e escuro
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("green")


class CalculadoraTarrafa(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("Calculadora de Tarrafa")
        self.centralizar_janela(largura=460, altura=690)
        self.resizable(False, False)

        # Sistema de Abas (Calculadora / Sobre)
        self.tabview = ctk.CTkTabview(self, corner_radius=16)
        self.tabview.pack(padx=20, pady=15, fill="both", expand=True)

        self.tab_calc = self.tabview.add("Calculadora")
        self.tab_sobre = self.tabview.add("Sobre")

        # Monta o conteúdo de cada aba
        self.construir_aba_calculadora()
        self.construir_aba_sobre()

        # Permite apertar Enter para calcular
        self.bind("<Return>", lambda event: self.calcular())

    def construir_aba_calculadora(self):
        # Título
        self.label_titulo = ctk.CTkLabel(
            self.tab_calc,
            text="Calculadora de Tarrafa",
            font=ctk.CTkFont(size=22, weight="bold"),
        )
        self.label_titulo.pack(pady=(12, 15))

        # Entrada: Tamanho da malha
        self.entry_malha = ctk.CTkEntry(
            self.tab_calc,
            placeholder_text="Tamanho da malha (cm)",
            width=320,
            height=38,
            corner_radius=8,
        )
        self.entry_malha.pack(pady=(5, 12))

        # Seletor moderno (Metros ou Braças)
        self.label_unidade = ctk.CTkLabel(
            self.tab_calc,
            text="Informar a roda em:",
            font=ctk.CTkFont(size=13),
            text_color="#B0B0B0",
        )
        self.label_unidade.pack(pady=(0, 4))

        self.seletor_unidade = ctk.CTkSegmentedButton(
            self.tab_calc,
            values=["Metros", "Braças"],
            width=320,
            height=34,
            command=self.atualizar_placeholder,
        )
        self.seletor_unidade.set("Metros")
        self.seletor_unidade.pack(pady=(0, 12))

        # Entrada: Roda da tarrafa
        self.entry_roda = ctk.CTkEntry(
            self.tab_calc,
            placeholder_text="Roda da tarrafa (metros)",
            width=320,
            height=38,
            corner_radius=8,
        )
        self.entry_roda.pack(pady=(0, 16))

        # Botão Calcular
        self.btn_calcular = ctk.CTkButton(
            self.tab_calc,
            text="Calcular Medidas",
            width=320,
            height=42,
            corner_radius=8,
            font=ctk.CTkFont(size=15, weight="bold"),
            command=self.calcular,
        )
        self.btn_calcular.pack(pady=(0, 16))

        # Painel de Resultados
        self.frame_resultado = ctk.CTkFrame(
            self.tab_calc, corner_radius=12, fg_color="#1E1E1E"
        )
        self.frame_resultado.pack(padx=20, pady=(0, 15), fill="both", expand=True)

        self.label_resultado = ctk.CTkLabel(
            self.frame_resultado,
            text="Preencha os campos acima e clique em Calcular.",
            font=ctk.CTkFont(family="Consolas", size=13),
            justify="left",
            text_color="#A0A0A0",
        )
        self.label_resultado.pack(padx=15, pady=15, anchor="w")

    def construir_aba_sobre(self):
        # Cartão interno da aba Sobre
        frame_sobre = ctk.CTkFrame(
            self.tab_sobre, corner_radius=14, fg_color="#1E1E1E"
        )
        frame_sobre.pack(padx=16, pady=16, fill="both", expand=True)

        # Nome do Programa
        lbl_nome = ctk.CTkLabel(
            frame_sobre,
            text="Calculadora de Tarrafa",
            font=ctk.CTkFont(size=20, weight="bold"),
        )
        lbl_nome.pack(pady=(18, 2))

        # Versão
        lbl_versao = ctk.CTkLabel(
            frame_sobre,
            text="Versão 1.0",
            font=ctk.CTkFont(size=12, weight="bold"),
            text_color="#2CC985",
        )
        lbl_versao.pack(pady=(0, 10))

        # Descrição do objetivo do software
        lbl_desc = ctk.CTkLabel(
            frame_sobre,
            text=(
                "Ferramenta gratuita desenvolvida para auxiliar pescadores\n"
                "e artesãos no cálculo rápido e preciso de malhas e\n"
                "alturas das carreiras crescentes."
            ),
            font=ctk.CTkFont(size=12),
            text_color="#D0D0D0",
            justify="center",
        )
        lbl_desc.pack(pady=(0, 12), padx=15)

        # Bloco com parâmetros técnicos usados
        frame_info = ctk.CTkFrame(
            frame_sobre, corner_radius=10, fg_color="#262626"
        )
        frame_info.pack(padx=18, pady=(0, 14), fill="x")

        lbl_info = ctk.CTkLabel(
            frame_info,
            text=(
                "• Conversão padrão: 1 braça = 1,78 m\n"
                "• Base de cálculo: 4 carreiras crescentes\n"
                "• Desenvolvido em Python + CustomTkinter"
            ),
            font=ctk.CTkFont(size=12),
            text_color="#B0B0B0",
            justify="left",
        )
        lbl_info.pack(padx=14, pady=10, anchor="w")

        # Bloco de Apoio / Doação via PIX
        frame_pix = ctk.CTkFrame(
            frame_sobre,
            corner_radius=10,
            fg_color="#232D28",
            border_width=1,
            border_color="#2CC985",
        )
        frame_pix.pack(padx=18, pady=(0, 14), fill="x")

        lbl_pix_titulo = ctk.CTkLabel(
            frame_pix,
            text="Apoie este projeto gratuito!",
            font=ctk.CTkFont(size=13, weight="bold"),
            text_color="#2CC985",
        )
        lbl_pix_titulo.pack(pady=(10, 2))

        lbl_pix_desc = ctk.CTkLabel(
            frame_pix,
            text="Se esta calculadora ajudou no seu trabalho,\nconsidere fazer uma doação de qualquer valor via PIX:",
            font=ctk.CTkFont(size=11),
            text_color="#E0E0E0",
            justify="center",
        )
        lbl_pix_desc.pack(pady=(0, 6), padx=10)

        lbl_chave_pix = ctk.CTkLabel(
            frame_pix,
            text="Chave PIX (Celular): 48996064798",
            font=ctk.CTkFont(family="Consolas", size=13, weight="bold"),
            text_color="#FFFFFF",
        )
        lbl_chave_pix.pack(pady=(0, 8))

        self.btn_copiar_pix = ctk.CTkButton(
            frame_pix,
            text="Copiar Chave PIX",
            width=190,
            height=30,
            corner_radius=6,
            font=ctk.CTkFont(size=12, weight="bold"),
            command=self.copiar_pix,
        )
        self.btn_copiar_pix.pack(pady=(0, 12))

        # Bloco do Criador
        lbl_criador = ctk.CTkLabel(
            frame_sobre,
            text="Criado por: Andre Ayvazian (PantroFloripa)",
            font=ctk.CTkFont(size=12, weight="bold"),
            text_color="#CCCCCC",
        )
        lbl_criador.pack(pady=(2, 8))

        # Botão clicável para abrir o GitHub
        btn_github = ctk.CTkButton(
            frame_sobre,
            text="GitHub: PantroFloripa",
            width=190,
            height=30,
            corner_radius=8,
            fg_color="#2B2B2B",
            hover_color="#3A3A3A",
            border_width=1,
            border_color="#454545",
            font=ctk.CTkFont(size=12),
            command=lambda: webbrowser.open("https://github.com"),
        )
        btn_github.pack(pady=(0, 14))

    def copiar_pix(self):
        self.clipboard_clear()
        self.clipboard_append("48996064798")
        self.update()
        self.btn_copiar_pix.configure(text="Chave Copiada!", fg_color="#1E8E5A")
        self.after(
            2500,
            lambda: self.btn_copiar_pix.configure(
                text="Copiar Chave PIX", fg_color=["#2CC985", "#2FA572"]
            ),
        )

    def centralizar_janela(self, largura, altura):
        self.update_idletasks()
        largura_tela = self.winfo_screenwidth()
        altura_tela = self.winfo_screenheight()
        pos_x = (largura_tela // 2) - (largura // 2)
        pos_y = (altura_tela // 2) - (altura // 2)
        self.geometry(f"{largura}x{altura}+{pos_x}+{pos_y}")

    def atualizar_placeholder(self, escolha):
        if escolha == "Metros":
            self.entry_roda.configure(placeholder_text="Roda da tarrafa (metros)")
        else:
            self.entry_roda.configure(placeholder_text="Roda da tarrafa (braças)")

    def calcular(self):
        texto_malha = self.entry_malha.get().replace(",", ".").strip()
        texto_roda = self.entry_roda.get().replace(",", ".").strip()

        if not texto_malha:
            self.mostrar_erro("Preencha o tamanho da malha.")
            return

        if not texto_roda:
            self.mostrar_erro("Preencha a roda da tarrafa.")
            return

        try:
            tamanho_malha = float(texto_malha)
            valor_roda = float(texto_roda)
        except ValueError:
            self.mostrar_erro("Digite apenas números válidos.")
            return

        if tamanho_malha <= 0:
            self.mostrar_erro("O tamanho da malha deve ser maior que zero.")
            return

        if valor_roda <= 0:
            self.mostrar_erro("A roda da tarrafa deve ser maior que zero.")
            return

        # Conversão conforme a opção selecionada
        if self.seletor_unidade.get() == "Metros":
            roda_tarrafa = valor_roda
            roda_tarrafa_bracas = roda_tarrafa / 1.78
        else:
            roda_tarrafa_bracas = valor_roda
            roda_tarrafa = roda_tarrafa_bracas * 1.78

        numero_total_malhas = round((roda_tarrafa * 100) / tamanho_malha)

                # Cálculo das malhas nas carreiras crescentes (números inteiros)
        malhas_cresc_04 = round(numero_total_malhas / 2)
        malhas_cresc_03 = round(malhas_cresc_04 / 2)
        malhas_cresc_02 = round(malhas_cresc_03 / 2)
        malhas_cresc_01 = round(malhas_cresc_02 / 2)

        # Cálculo das alturas
        alt_carreira_cresc_04 = roda_tarrafa / math.pi / 2
        alt_carreira_cresc_03 = alt_carreira_cresc_04 / 2
        alt_carreira_cresc_02 = alt_carreira_cresc_03 / 2
        alt_carreira_cresc_01 = alt_carreira_cresc_02 / 2

        resultado = (
            f"Roda: {roda_tarrafa:.2f} m ({roda_tarrafa_bracas:.2f} braças)\n"
            f"Total na roda: {numero_total_malhas} malhas\n"
            f"{'-' * 36}\n"
            f"Carreira 01: {malhas_cresc_01} malhas | Alt: {alt_carreira_cresc_01:.2f} m\n"
            f"Carreira 02: {malhas_cresc_02} malhas | Alt: {alt_carreira_cresc_02:.2f} m\n"
            f"Carreira 03: {malhas_cresc_03} malhas | Alt: {alt_carreira_cresc_03:.2f} m\n"
            f"Carreira 04: {malhas_cresc_04} malhas | Alt: {alt_carreira_cresc_04:.2f} m"
        )

        self.label_resultado.configure(text=resultado, text_color="#FFFFFF")

    def mostrar_erro(self, mensagem):
        self.label_resultado.configure(text=f"Aviso: {mensagem}", text_color="#FF5555")


if __name__ == "__main__":
    app = CalculadoraTarrafa()
    app.mainloop()
