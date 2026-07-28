from orcamento import orcamento
from Imovel import Apartamento, Casa, Estudio

from interface.login import TelaLogin

def main():
    print("==== Sistema de Orçamento ====\n")
    print("Tipo de imóvel:")
    print("1 - Apartamento")
    print("2 - Casa")
    print("3 - Estúdio\n")

    tipo = input("Escolha (1/2/3): ")

    if tipo == "1":
        quartos = int(input("Número de quartos: "))
        garagem = input("Tem garagem? (s/n): ").lower() == "s"
        criancas = input("Tem crianças? (s/n): ").lower() == "s"
        imovel = Apartamento(quartos=quartos, garagem=garagem, tem_criancas=criancas)
        nome = "Apartamento"

    elif tipo == "2":
        quartos = int(input("Número de quartos: "))
        garagem = input("Tem garagem? (s/n): ").lower() == "s"
        imovel = Casa(quartos=quartos, garagem=garagem)
        nome = "Casa"

    elif tipo == "3":
        vagas = int(input("Vagas extras (além das 2 incluídas): "))
        imovel = Estudio(vagas_extras=vagas)
        nome = "Estúdio"

    else:
        print("Opção inválida!")
        return

    while True:
        try:
            num_parcelas = int(input("Número de parcelas do contrato (1-5): "))
            if 1 <= num_parcelas <= 5:
                break
            print("Digite um número entre 1 e 5!")
        except ValueError:
            print("Digite um número válido!")

    orc = orcamento(nome, num_parcelas)
    total = imovel.calcular_total()
    parcela = imovel.parcelas_contrato(num_parcelas)

    print(f"\n{'='*40}")
    print(f"Imóvel: {nome}")
    print(f"Aluguel mensal: R$ {total:.2f}")
    print(f"Parcela do contrato: R$ {parcela:.2f}")
    print(f"Total primeiro mês: R$ {total + parcela:.2f}")
    print(f"{'='*40}\n")

    salvar = input("Gerar CSV? (s/n): ").lower()
    if salvar == "s":
        orc.gerar_csv(imovel)

if __name__ == "__main__":
    TelaLogin().iniciar()