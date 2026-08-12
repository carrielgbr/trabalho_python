import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import tkinter as tk
from tkinter import messagebox, filedialog
from Imovel import Apartamento, Casa, Estudio
from orcamento import orcamento as Orcamento


class TelaOrcamento:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Realm Imóveis — Novo Orçamento")
        self.root.geometry("520x560")
        self.root.resizable(False, False)
        self.root.configure(bg="#0a0e17")

        self.passo_atual = 1
        self.tipo_escolhido = None
        self.imovel_gerado = None
        self.parcelas_geradas = 1

        self._passo1()

    def _limpar_tela(self):
        for widget in self.root.winfo_children():
            widget.destroy()

    def _header(self, passo):
        tk.Label(self.root, text="Realm Imóveis",
                 bg="#0a0e17", fg="#00d4ff",
                 font=("Arial", 18, "bold")).pack(pady=(30, 4))

        tk.Label(self.root, text=f"Passo {passo} de 3",
                 bg="#0a0e17", fg="#64748b",
                 font=("Arial", 10)).pack()

        frame_prog = tk.Frame(self.root, bg="#0a0e17")
        frame_prog.pack(pady=10)
        for i in range(1, 4):
            cor = "#00d4ff" if i <= passo else "#1e2d40"
            tk.Frame(frame_prog, bg=cor,
                     width=120, height=4).pack(side="left", padx=4)

        tk.Frame(self.root, bg="#1e2d40", height=1).pack(fill="x", padx=40, pady=10)

    def _construir_nav(self, mostrar_voltar=None):
        frame_nav = tk.Frame(self.root, bg="#0a0e17")
        frame_nav.place(x=10, y=10)

        tk.Button(frame_nav, text="🏠",
                  bg="#0a0e17", fg="#64748b",
                  font=("Arial", 14), relief="flat",
                  cursor="hand2",
                  activeforeground="#00d4ff",
                  command=self._voltar_principal).pack(side="left", padx=4)

        if mostrar_voltar:
            tk.Button(frame_nav, text="← Voltar",
                      bg="#0a0e17", fg="#64748b",
                      font=("Arial", 10), relief="flat",
                      cursor="hand2",
                      activeforeground="#e2e8f0",
                      command=mostrar_voltar).pack(side="left", padx=4)

    def _campo_label(self, frame, texto):
        tk.Label(frame, text=texto,
                 bg="#111827", fg="#94a3b8",
                 font=("Arial", 10)).pack(anchor="w", padx=20, pady=(14, 4))

    # ─── PASSO 1 ────────────────────────────────────────────
    def _passo1(self):
        self._limpar_tela()
        self._header(1)
        self._construir_nav()

        tk.Label(self.root, text="Qual tipo de imóvel?",
                 bg="#0a0e17", fg="#e2e8f0",
                 font=("Arial", 13, "bold")).pack(pady=(10, 20))

        frame = tk.Frame(self.root, bg="#0a0e17")
        frame.pack()

        tipos = [
            ("🏢  Apartamento", "apartamento"),
            ("🏠  Casa",        "casa"),
            ("🏨  Estúdio",     "estudio"),
        ]

        for label, valor in tipos:
            tk.Button(frame, text=label,
                      bg="#111827", fg="#e2e8f0",
                      font=("Arial", 12), relief="flat",
                      cursor="hand2", width=22, height=2,
                      highlightbackground="#1e2d40",
                      highlightthickness=1,
                      activebackground="#00d4ff",
                      activeforeground="#0a0e17",
                      command=lambda v=valor: self._escolher_tipo(v)
                      ).pack(pady=6)

    def _escolher_tipo(self, tipo):
        self.tipo_escolhido = tipo
        self._passo2()

    # ─── PASSO 2 ────────────────────────────────────────────
    def _passo2(self):
        self._limpar_tela()
        self._header(2)
        self._construir_nav(mostrar_voltar=self._passo1)

        tk.Label(self.root, text="Detalhes do imóvel",
                 bg="#0a0e17", fg="#e2e8f0",
                 font=("Arial", 13, "bold")).pack(pady=(10, 16))

        frame = tk.Frame(self.root, bg="#111827",
                         highlightbackground="#1e2d40",
                         highlightthickness=1)
        frame.pack(padx=40, fill="x")

        self.vars = {}

        if self.tipo_escolhido in ("apartamento", "casa"):
            self._campo_label(frame, "Número de quartos:")
            self.vars["quartos"] = tk.IntVar(value=1)
            f_quartos = tk.Frame(frame, bg="#111827")
            f_quartos.pack(anchor="w", padx=20, pady=(0, 12))
            for q in [1, 2]:
                tk.Radiobutton(f_quartos, text=f"{q} quarto{'s' if q > 1 else ''}",
                               variable=self.vars["quartos"], value=q,
                               bg="#111827", fg="#e2e8f0",
                               selectcolor="#0f172a",
                               activebackground="#111827",
                               font=("Arial", 11)).pack(side="left", padx=8)

            self.vars["garagem"] = tk.BooleanVar()
            tk.Checkbutton(frame, text="Incluir vaga de garagem  (+R$ 300,00)",
                           variable=self.vars["garagem"],
                           bg="#111827", fg="#94a3b8",
                           selectcolor="#0f172a",
                           activebackground="#111827",
                           font=("Arial", 11)).pack(anchor="w", padx=20, pady=(0, 12))

            if self.tipo_escolhido == "apartamento":
                self.vars["criancas"] = tk.BooleanVar(value=True)
                tk.Checkbutton(frame, text="Possui crianças?  (sem crianças = 5% desconto)",
                               variable=self.vars["criancas"],
                               bg="#111827", fg="#94a3b8",
                               selectcolor="#0f172a",
                               activebackground="#111827",
                               font=("Arial", 11)).pack(anchor="w", padx=20, pady=(0, 16))

        elif self.tipo_escolhido == "estudio":
            self._campo_label(frame, "Vagas extras de estacionamento:")
            self.vars["vagas"] = tk.IntVar(value=0)
            tk.Label(frame, text="(Pacote 2 vagas = R$ 250,00 · cada extra = R$ 60,00)",
                     bg="#111827", fg="#64748b",
                     font=("Arial", 9)).pack(anchor="w", padx=20)
            tk.Spinbox(frame, from_=0, to=10,
                       textvariable=self.vars["vagas"],
                       bg="#0f172a", fg="#e2e8f0",
                       font=("Arial", 12), width=6,
                       buttonbackground="#1e2d40").pack(anchor="w", padx=20, pady=(4, 16))

        self._campo_label(frame, "Parcelas do contrato (R$ 2.000,00):")
        self.vars["parcelas"] = tk.IntVar(value=1)
        f_parc = tk.Frame(frame, bg="#111827")
        f_parc.pack(anchor="w", padx=20, pady=(0, 16))
        for p in range(1, 6):
            tk.Radiobutton(f_parc, text=f"{p}x",
                           variable=self.vars["parcelas"], value=p,
                           bg="#111827", fg="#e2e8f0",
                           selectcolor="#0f172a",
                           activebackground="#111827",
                           font=("Arial", 11)).pack(side="left", padx=6)

        tk.Button(self.root, text="Gerar Orçamento →",
                  bg="#00d4ff", fg="#0a0e17",
                  font=("Arial", 12, "bold"),
                  relief="flat", cursor="hand2",
                  activebackground="#7c3aed",
                  activeforeground="#ffffff",
                  command=self._gerar_orcamento).pack(padx=40, fill="x",
                                                      pady=16, ipady=10)

    # ─── GERAR E PASSO 3 ────────────────────────────────────
    def _gerar_orcamento(self):
        tipo = self.tipo_escolhido
        parcelas = self.vars["parcelas"].get()

        if tipo == "apartamento":
            imovel = Apartamento(
                quartos=self.vars["quartos"].get(),
                garagem=self.vars["garagem"].get(),
                tem_criancas=self.vars["criancas"].get()
            )
        elif tipo == "casa":
            imovel = Casa(
                quartos=self.vars["quartos"].get(),
                garagem=self.vars["garagem"].get()
            )
        else:
            imovel = Estudio(vagas_extras=self.vars["vagas"].get())

        self.imovel_gerado = imovel
        self.parcelas_geradas = parcelas
        self._passo3(imovel, parcelas)

    def _passo3(self, imovel, parcelas):
        self._limpar_tela()
        self._header(3)
        self._construir_nav(mostrar_voltar=self._passo2)

        total = imovel.calcular_total()
        parcela_contrato = imovel.parcelas_contrato(parcelas)

        tk.Label(self.root, text="Resumo do Orçamento",
                 bg="#0a0e17", fg="#e2e8f0",
                 font=("Arial", 13, "bold")).pack(pady=(10, 16))

        frame = tk.Frame(self.root, bg="#111827",
                         highlightbackground="#1e2d40",
                         highlightthickness=1)
        frame.pack(padx=40, fill="x")

        dados = [
            ("Tipo de imóvel",      self.tipo_escolhido.capitalize()),
            ("Aluguel mensal",      f"R$ {total:.2f}"),
            ("Parcela do contrato", f"R$ {parcela_contrato:.2f}  ({parcelas}x)"),
            ("Total 1º mês",        f"R$ {total + parcela_contrato:.2f}"),
        ]

        for i, (label, valor) in enumerate(dados):
            cor_bg = "#0f172a" if i % 2 == 0 else "#111827"
            row = tk.Frame(frame, bg=cor_bg)
            row.pack(fill="x")
            tk.Label(row, text=label, bg=cor_bg, fg="#94a3b8",
                     font=("Arial", 11), width=22,
                     anchor="w").pack(side="left", padx=16, pady=10)
            tk.Label(row, text=valor, bg=cor_bg, fg="#00d4ff",
                     font=("Arial", 11, "bold")).pack(side="right", padx=16)

        # botões
        frame_btns = tk.Frame(self.root, bg="#0a0e17")
        frame_btns.pack(padx=40, fill="x", pady=16)

        tk.Button(frame_btns, text="💾  Exportar CSV",
                  bg="#111827", fg="#10b981",
                  font=("Arial", 11, "bold"),
                  relief="flat", cursor="hand2",
                  highlightbackground="#1e2d40",
                  highlightthickness=1,
                  activebackground="#10b981",
                  activeforeground="#0a0e17",
                  command=self._exportar_csv).pack(side="left", ipady=8,
                                                   padx=(0, 4), fill="x", expand=True)

        tk.Button(frame_btns, text="➕  Novo",
                  bg="#111827", fg="#00d4ff",
                  font=("Arial", 11, "bold"),
                  relief="flat", cursor="hand2",
                  highlightbackground="#1e2d40",
                  highlightthickness=1,
                  activebackground="#00d4ff",
                  activeforeground="#0a0e17",
                  command=self._passo1).pack(side="left", ipady=8,
                                             padx=4, fill="x", expand=True)

        tk.Button(frame_btns, text="🏠  Menu",
                  bg="#111827", fg="#7c3aed",
                  font=("Arial", 11, "bold"),
                  relief="flat", cursor="hand2",
                  highlightbackground="#1e2d40",
                  highlightthickness=1,
                  activebackground="#7c3aed",
                  activeforeground="#ffffff",
                  command=self._voltar_principal).pack(side="left", ipady=8,
                                                       padx=(4, 0), fill="x", expand=True)

    def _exportar_csv(self):
        arquivo = filedialog.asksaveasfilename(
            defaultextension=".csv",
            filetypes=[("CSV", "*.csv")],
            initialfile="orcamento_realm.csv"
        )
        if arquivo:
            orc = Orcamento(self.tipo_escolhido, self.parcelas_geradas)
            orc.gerar_csv(self.imovel_gerado, arquivo)
            messagebox.showinfo("Sucesso", "CSV exportado com sucesso!")

    def _voltar_principal(self):
        self.root.destroy()
        from interface.principal import TelaPrincipal
        TelaPrincipal().iniciar()

    def iniciar(self):
        self.root.mainloop()
