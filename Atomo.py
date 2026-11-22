from Tipo import Tipo

class Atomo:
    def __init__(
        self,
        tipo=None,
        tokens=None,
        cod=None,
        indiceTabSimb=0,
        linha=0,
        qtdChatAntesTrunc=0,
        qtdChatDepoisTrunc=0
    ):
        self.tipo = tipo
        self.tokens = tokens
        self.cod = cod
        self.indiceTabSimb = indiceTabSimb
        self.linha = linha
        self.qtdChatAntesTrunc = qtdChatAntesTrunc
        self.qtdChatDepoisTrunc = qtdChatDepoisTrunc