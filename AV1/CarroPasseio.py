from Veiculo import Veiculo
class CarroPasseio(Veiculo):
    def __init__(self,marca,modelo,ano_fabricacao,chassi,cor,quilometragem,numero_portas,tipo_combustivel):
        super().__init__(marca,modelo,ano_fabricacao,chassi,cor,quilometragem)
        self.numero_portas = numero_portas
        self.tipo_combustivel = tipo_combustivel
    
    
    def calcular_depreciacao(anos_uso, taxa_extra):
        pass
    

    def exibir_informacoes(detalhado):
        pass