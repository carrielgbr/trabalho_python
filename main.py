class Imovel:
    def __init__(self):
        self.valor_base = 0
        self.garagem = False

    def calcular_total(self):
        pass

class Apartamento(Imovel):
    pass

class Casa(Imovel):
    pass

class Estudio(Imovel):
    pass

class orcamento:
    def __init__(self, imovel):
        self.imovel = imovel

    def gerar_csv(self):
        pass


class Login:
    pass