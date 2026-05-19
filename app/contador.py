class ContadorColonias:
    """
    Gerenciador de dados de microbiologia para determinacao de UFC
    e tratamento estatistico de duplicatas ou triplicatas de placas.
    """

    def __init__(self, contagem_placa: int, fator: int, volume: float):
        self.contagem = contagem_placa
        self.fator = fator
        self.volume = volume

    def placa_dentro_da_faixa(self) -> bool:
        # Regra classica de microbiologia (faixa de 30 a 300 colonias)
        return 30 <= self.contagem <= 300

    def obter_ufc_final(self) -> float:
        if self.contagem < 0 or self.fator <= 0 or self.volume <= 0:
            raise ValueError("Dados experimentais incompativeis com a realidade.")
        return round((self.contagem * self.fator) / self.volume, 2)

    @staticmethod
    def calcular_media_multiplas_placas(lista_contagens: list, fator: int, volume: float) -> float:
        """Funcao robusta para tirar a media de ufc de um experimento completo."""
        if not lista_contagens:
            return 0.0
            
        soma_ufc = 0.0
        for contagem in lista_contagens:
            instancia = ContadorColonias(contagem, fator, volume)
            soma_ufc += instancia.obter_ufc_final()
            
        return round(soma_ufc / len(lista_contagens), 2)