class Imovel:
    valor_contrato = 2000.00

    def __init__(self):
        self.valor_base = 0
        self.garagem = False
        self.quartos = 1

    def calcular_total(self):
        total = self.valor_base
        if self.garagem:
            total += 300.00
        return total

    def parcelas_contrato(self, num_parcelas):
        return self.valor_contrato / num_parcelas

class Apartamento(Imovel):
    def __init__(self, quartos=1, garagem=False, tem_criancas=True):
        super().__init__()
        self.valor_base = 700.00 * quartos
        self.quartos = quartos
        self.garagem = garagem
        self.tem_criancas = tem_criancas

    def calcular_total(self):
        total = super().calcular_total()
        if self.quartos == 2:
            total += 200.00
        if not self.tem_criancas:
            total *= 0.95
        return total

class Casa(Imovel):
    def __init__(self, quartos=1, garagem=False):
        super().__init__()
        self.valor_base = 900.00 * quartos
        self.quartos = quartos
        self.garagem = garagem

    def calcular_total(self):
        total = super().calcular_total()
        if self.quartos == 2:
            total += 250.00
        return total
        

class Estudio(Imovel):
    def __init__(self, vagas_extras=0):
        super().__init__()
        self.valor_base = 1200.00
        self.vagas_extras = vagas_extras

    def calcular_total(self):
        total = self.valor_base
        if self.vagas_extras > 0:
            total += 250.00
            total += self.vagas_extras * 60.00
        return total

"""class orcamento:
    def __init__(self, imovel):
        self.imovel = imovel

    def gerar_csv(self):
        pass


class Login:
    pass
"""
# TESTE — apaga depois
ap = Apartamento(quartos=2, garagem=True, tem_criancas=False)
print(f"Apartamento: R$ {ap.calcular_total():.2f}")

casa = Casa(quartos=2, garagem=True)
print(f"Casa: R$ {casa.calcular_total():.2f}")

est = Estudio(vagas_extras=2)
print(f"Estudio: R$ {est.calcular_total():.2f}")