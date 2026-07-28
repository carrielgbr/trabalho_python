import csv

class orcamento:
    def __init__(self, imovel, num_parcelas):
        self.imovel = imovel
        self.num_parcelas = num_parcelas

    def gerar_csv(self, imovel, nome_arquivo="orcamento.csv"):
        aluguel = imovel.calcular_total()
        parcela_contrato = imovel.parcelas_contrato(self.num_parcelas)

        with open(nome_arquivo, 'w', newline='', encoding='utf-8') as csvfile:
            write = csv.writer(csvfile)
            write.writerow(['Mês', 'Aluguel', 'Parcela Contrato', 'Total' ])

            for mes in range(1, 13):
                parcela = parcela_contrato if mes <= self.num_parcelas else 0
                total_mes = aluguel + parcela
                write.writerow([f"Mês{mes}",f"R${aluguel:.2f}",
                                f"R${parcela:.2f}", f"R${total_mes:.2f}"])

        print(f"Arquivo {nome_arquivo} gerado com sucesso!")