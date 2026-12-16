import tkinter as tk
from tkinter import ttk

FUNDO = "#111218"
CAMPO = "#242631"
TEXTO = "#FAFAFC"
DESTAQUE = "#FF8066"
FONTE = ("Segoe UI", 11)


class Janela(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Predict Filmes")
        self.geometry("900x600")
        self.configure(bg=FUNDO)
        self.configurar_estilo()

        self.formulario = tk.Frame(self, bg=FUNDO)
        self.formulario.pack(expand=True, padx=32, pady=24)
        self.criar_cabecalho()
        self.criar_seletores()
        self.criar_campo_duracao()
        self.criar_botao()
        self.bind("<Return>", lambda evento: self.recomendar_filme())
        self.update_idletasks()
        self.minsize(max(900, self.winfo_reqwidth()), max(600, self.winfo_reqheight()))

    def configurar_estilo(self):
        estilo = ttk.Style(self)
        estilo.theme_use("clam")
        self.option_add("*TCombobox*Listbox.font", FONTE)
        self.option_add("*TCombobox*Listbox.selectBackground", "#51434A")
        for tipo in ("TCombobox", "TEntry"):
            estilo.configure(
                tipo, padding=10, foreground=TEXTO, fieldbackground=CAMPO,
                background=CAMPO, arrowcolor=TEXTO, insertcolor=TEXTO,
                bordercolor="#434655", lightcolor=CAMPO, darkcolor=CAMPO
            )
            estilo.map(tipo, bordercolor=[("focus", DESTAQUE)])
        estilo.map(
            "TCombobox", fieldbackground=[("readonly", CAMPO)],
            foreground=[("readonly", TEXTO)], background=[("active", "#383B49")],
            selectbackground=[("readonly", CAMPO)], selectforeground=[("readonly", TEXTO)]
        )

    def criar_cabecalho(self):
        self.nome_app = tk.Label(
            self.formulario, text="▶  Predict Filmes", bg=FUNDO,
            fg=DESTAQUE, font=("Segoe UI", 14, "bold")
        )
        self.nome_app.pack(anchor="w")
        self.label_pergunta = tk.Label(
            self.formulario, text="O que você quer assistir hoje?",
            bg=FUNDO, fg=TEXTO, font=("Segoe UI", 24, "bold")
        )
        self.label_pergunta.pack(anchor="w", pady=(6, 22))

    def criar_seletores(self):
        generos = [
            "Ação", "Comédia", "Drama", "Terror", "Ficção científica",
            "Documentário", "Fatos reais", "Romance"
        ]
        idiomas = ["Português", "Inglês", "Espanhol"]

        linha = tk.Frame(self.formulario, bg=FUNDO)
        linha.pack(fill="x")
        linha.columnconfigure((0, 1), weight=1, uniform="seletor")
        for coluna, texto in enumerate(("Gênero", "Idioma original")):
            rotulo = tk.Label(linha, text=texto, font=FONTE, bg=FUNDO, fg=TEXTO)
            rotulo.grid(row=0, column=coluna, sticky="w", padx=(coluna * 10, 0))

        self.selecao_generos = ttk.Combobox(
            linha, values=generos, state="readonly", font=FONTE, width=22
        )
        self.selecao_generos.set("Selecione um gênero")
        self.selecao_generos.grid(row=1, column=0, sticky="ew", padx=(0, 10), pady=6)

        self.selecao_idiomas = ttk.Combobox(
            linha, values=idiomas, state="readonly", font=FONTE, width=22
        )
        self.selecao_idiomas.set("Selecione um idioma")
        self.selecao_idiomas.grid(row=1, column=1, sticky="ew", padx=(10, 0), pady=6)
        for seletor in (self.selecao_generos, self.selecao_idiomas):
            seletor.bind("<<ComboboxSelected>>", self.limpar_mensagem)

    def criar_campo_duracao(self):
        self.label_duracao = tk.Label(
            self.formulario, text="Duração máxima em minutos",
            font=FONTE, bg=FUNDO, fg=TEXTO
        )
        self.label_duracao.pack(anchor="w", pady=(12, 6))
        self.duracao = tk.StringVar()
        self.entrada_duracao = ttk.Entry(
            self.formulario, textvariable=self.duracao, font=FONTE
        )
        self.entrada_duracao.pack(fill="x")
        self.duracao.trace_add("write", self.limpar_mensagem)

    def criar_botao(self):
        self.botao_recomendar = tk.Button(
            self.formulario, text="Recomendar", command=self.recomendar_filme,
            font=("Segoe UI", 12, "bold"), bg=DESTAQUE, fg=FUNDO,
            activebackground="#FFB19F", activeforeground=FUNDO,
            relief="flat", borderwidth=0, cursor="hand2", pady=10
        )
        self.botao_recomendar.pack(fill="x", pady=(24, 8))
        self.botao_recomendar.bind("<Enter>", lambda e: e.widget.configure(bg="#FF9883"))
        self.botao_recomendar.bind("<Leave>", lambda e: e.widget.configure(bg=DESTAQUE))
        self.mensagem = tk.Label(self.formulario, text="", font=FONTE, bg=FUNDO)
        self.mensagem.pack(anchor="w")

    def limpar_mensagem(self, *_):
        self.mensagem.configure(text="")

    def mostrar_erro(self, campo, texto):
        self.mensagem.configure(text=texto, fg="#FFAC99")
        campo.focus_set()

    def recomendar_filme(self):
        if self.selecao_generos.current() == -1:
            self.mostrar_erro(self.selecao_generos, "Escolha um gênero.")
            return
        if self.selecao_idiomas.current() == -1:
            self.mostrar_erro(self.selecao_idiomas, "Escolha o idioma original.")
            return

        minutos = self.entrada_duracao.get().strip()
        try:
            duracao = int(minutos)
        except ValueError:
            duracao = 0
        if not minutos.isdecimal() or duracao < 1:
            self.mostrar_erro(self.entrada_duracao, "Digite um número inteiro de minutos maior que zero.")
            return

        genero = self.selecao_generos.get()
        idioma = self.selecao_idiomas.get()
        self.mensagem.configure(
            text=f"Filtros aplicados · {genero} · {idioma} · até {duracao} min",
            fg="#94E5C3"
        )
        print(f"Gênero: {genero}\nIdioma: {idioma}\nDuração máxima: {duracao} minutos")


if __name__ == "__main__":
    janela = Janela()
    janela.mainloop()
