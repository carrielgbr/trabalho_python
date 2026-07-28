import tkinter as tk
from tkinter import messagebox
from database.db import verificar_login

class TelaLogin:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Realm Imóveis — Login")
        self.root.geometry("420x520")
        self.root.resizable(False, False)
        self.root.configure(bg="#0a0e17")

        self._construir_tela()

    def _construir_tela(self):
        # título
        tk.Label(self.root, text="Realm Imóveis",
                 bg="#0a0e17", fg="#00d4ff",
                 font=("Arial", 24, "bold")).pack(pady=(50, 4))

        tk.Label(self.root, text="Sistema de Orçamento",
                 bg="#0a0e17", fg="#64748b",
                 font=("Arial", 11)).pack(pady=(0, 40))

        # frame do formulário
        frame = tk.Frame(self.root, bg="#111827",
                         highlightbackground="#1e2d40",
                         highlightthickness=1)
        frame.pack(padx=40, fill="x")

        # usuário
        tk.Label(frame, text="Usuário",
                 bg="#111827", fg="#94a3b8",
                 font=("Arial", 10)).pack(anchor="w", padx=20, pady=(24, 4))

        self.entry_user = tk.Entry(frame,
                                   bg="#0f172a", fg="#e2e8f0",
                                   insertbackground="#00d4ff",
                                   relief="flat", font=("Arial", 12),
                                   highlightbackground="#1e2d40",
                                   highlightthickness=1)
        self.entry_user.pack(padx=20, fill="x", ipady=8)

        # senha
        tk.Label(frame, text="Senha",
                 bg="#111827", fg="#94a3b8",
                 font=("Arial", 10)).pack(anchor="w", padx=20, pady=(16, 4))

        self.entry_pass = tk.Entry(frame,
                                   show="●",
                                   bg="#0f172a", fg="#e2e8f0",
                                   insertbackground="#00d4ff",
                                   relief="flat", font=("Arial", 12),
                                   highlightbackground="#1e2d40",
                                   highlightthickness=1)
        self.entry_pass.pack(padx=20, fill="x", ipady=8, pady=(0, 24))

        # botão login
        btn = tk.Button(self.root, text="Entrar",
                        bg="#00d4ff", fg="#0a0e17",
                        font=("Arial", 12, "bold"),
                        relief="flat", cursor="hand2",
                        activebackground="#7c3aed",
                        activeforeground="#ffffff",
                        command=self._fazer_login)
        btn.pack(padx=40, fill="x", pady=20, ipady=10)

        # bind Enter
        self.root.bind("<Return>", lambda e: self._fazer_login())

        # rodapé
        tk.Label(self.root, text="© 2026 Realm Imóveis",
                 bg="#0a0e17", fg="#334155",
                 font=("Arial", 9)).pack(side="bottom", pady=16)

    def _fazer_login(self):
        user = self.entry_user.get()
        senha = self.entry_pass.get()

        if not user or not senha:
            messagebox.showwarning("Atenção", "Preencha todos os campos!")
            return

        if verificar_login(user, senha):
            self.root.destroy()
            from interface.principal import TelaPrincipal
            TelaPrincipal().iniciar()
        else:
            messagebox.showerror("Erro", "Usuário ou senha incorretos!")
            self.entry_pass.delete(0, tk.END)

    def iniciar(self):
        self.root.mainloop()