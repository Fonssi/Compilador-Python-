class Atomo:
    def __init__(self, tipo=None, tokens=None, cod=None, indiceTabSimb=0,
                 linha=0, qtdChatAntesTrunc=0, qtdChatDepoisTrunc=0):
        # Armazena todas as informacoes extraidas de um lexema.
        self.tipo = tipo
        self.tokens = tokens
        self.cod = cod
        self.indiceTabSimb = indiceTabSimb
        self.linha = linha
        self.qtdChatAntesTrunc = qtdChatAntesTrunc
        self.qtdChatDepoisTrunc = qtdChatDepoisTrunc

    # Metodos de acesso aos atributos do atomo.
    def getTipo(self): return self.tipo
    def getTokens(self): return self.tokens
    def getCod(self): return self.cod
    def getIndiceTabSimb(self): return self.indiceTabSimb
    def setIndiceTabSimb(self, value): self.indiceTabSimb = value
    def getLinha(self): return self.linha
    def getQtdChatAntesTrunc(self): return self.qtdChatAntesTrunc
    def getQtdChatDepoisTrunc(self): return self.qtdChatDepoisTrunc
