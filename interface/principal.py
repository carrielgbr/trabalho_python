import tkinter as tk

class TelaPrincipal:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Realm Imóveis — Principal")
        self.root.geometry("520x420")
        self.root.resizable(False, False)
        self.root.configure(bg="#0a0e17")

        self._construir_tela()

    def _construir_tela(self):
        # header
        tk.Label(self.root, text="Realm Imóveis",
                 bg="#0a0e17", fg="#00d4ff",
                 font=("Arial", 22, "bold")).pack(pady=(40, 4))

        tk.Label(self.root, text="Bem-vindo, admin!",
                 bg="#0a0e17", fg="#64748b",
                 font=("Arial", 11)).pack(pady=(0, 40))

        # linha divisória
        tk.Frame(self.root, bg="#1e2d40", height=1).pack(fill="x", padx=40)

        # frame dos botões
        frame_btns = tk.Frame(self.root, bg="#0a0e17")
        frame_btns.pack(pady=40)

        # botão novo orçamento
        btn_orcamento = tk.Button(
            frame_btns,
            text="🏠  Novo Orçamento",
            bg="#111827", fg="#00d4ff",
            font=("Arial", 13, "bold"),
            relief="flat", cursor="hand2",
            width=18, height=3,
            highlightbackground="#1e2d40",
            highlightthickness=1,
            activebackground="#00d4ff",
            activeforeground="#0a0e17",
            command=self._abrir_orcamento
        )
        btn_orcamento.grid(row=0, column=0, padx=12)

        # botão orçamentos realizados
        btn_historico = tk.Button(
            frame_btns,
            text="📋  Orçamentos\n    Realizados",
            bg="#111827", fg="#7c3aed",
            font=("Arial", 13, "bold"),
            relief="flat", cursor="hand2",
            width=18, height=3,
            highlightbackground="#1e2d40",
            highlightthickness=1,
            activebackground="#7c3aed",
            activeforeground="#ffffff",
            command=self._abrir_historico
        )
        btn_historico.grid(row=0, column=1, padx=12)

        # botão sair
        tk.Button(self.root, text="Sair",
                  bg="#0a0e17", fg="#334155",
                  font=("Arial", 10),
                  relief="flat", cursor="hand2",
                  activeforeground="#ff5f57",
                  command=self.root.destroy).pack(side="bottom", pady=20)

        # rodapé
        tk.Label(self.root, text="© 2026 Realm Imóveis",
                 bg="#0a0e17", fg="#334155",
                 font=("Arial", 9)).pack(side="bottom")

    def _abrir_orcamento(self):
        self.root.destroy()
        from interface.orcamento_tela import TelaOrcamento
        TelaOrcamento().iniciar()

    def _abrir_historico(self):
        # por enquanto placeholder
        tk.messagebox.showinfo("Em breve", "Funcionalidade em desenvolvimento!")

    def iniciar(self):
        self.root.mainloop()