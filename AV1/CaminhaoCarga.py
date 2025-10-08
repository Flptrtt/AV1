from Veiculo import Veiculo
class CaminhaoCarga(Veiculo):
    def __init__(self,marca,modelo,ano_fabricacao,chassi,cor,quilometragem,capacidade_toneladas,eixos):
        super().__init__(marca,modelo,ano_fabricacao,chassi,cor,quilometragem)
        self.numero_portas = capacidade_toneladas
        self.tipo_combustivel = eixos


    def registrar_vistoria(motivo, multa):
        pass


    def exibir_informacoes(detalhado):
        pass