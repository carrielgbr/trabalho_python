import csv

class orcamento:
    def __init__(self, imovel, num_parcelas):
        self.imovel = imovel
        self.num_parcelas = num_parcelas

    def gerar_csv(self, nome_arquivo="orcamento.csv"):
        with open(nome_arquivo, 'w', newline='', encoding='utf-8') as csvfile:
            write = csv.writer(csvfile)

            write.writerow(['Imóvel', 'Número de parcelas'])

            write.writerow([self.imovel, self.num_parcelas])

        print(f"Arquivo {nome_arquivo} gerado com sucesso!")

orcamento = orcamento("Apartamento Centro", 12)
orcamento.gerar_csv()