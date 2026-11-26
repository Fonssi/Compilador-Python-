class Simbolo:
    def __init__(self, entrada, codigo, lexeme, antes, depois, tipo, linhas):
        self.entrada, self.codigo, self.lexeme = entrada, codigo, lexeme
        self.qtdChatAntesTrunc, self.qtdCharDepoisTrunc = antes, depois
        self.tipoSimb, self.linhas = tipo, list(linhas)
    def get_entrada(self): return self.entrada
    def get_codigo(self): return self.codigo
    def get_lexeme(self): return self.lexeme
    def get_qtd_chat_antes_trunc(self): return self.qtdChatAntesTrunc
    def get_qtd_char_depois_trunc(self): return self.qtdCharDepoisTrunc
    def get_tipo_simb(self): return self.tipoSimb
    def get_linhas(self): return self.linhas

class TabelSim:
    def __init__(self, simbolosAtomo=None):
        self.simbolosAtomo = simbolosAtomo if simbolosAtomo is not None else []
    def set_simbolos_atomo(self, itens): self.simbolosAtomo = itens
    def get_simbolos_atomo(self): return self.simbolosAtomo
    def getSimbolosAtomo(self): return self.simbolosAtomo
    def add_na_tabela(self, atomo, entrada, linhas):
        chave = (atomo.tokens, atomo.cod)
        for s in self.simbolosAtomo:
            if (s.lexeme, s.codigo) == chave:
                for linha in linhas:
                    if linha not in s.linhas: s.linhas.append(linha)
                atomo.indiceTabSimb = self.simbolosAtomo.index(s) + 1
                return
        s = Simbolo(entrada, atomo.cod, atomo.tokens, atomo.qtdChatAntesTrunc,
                    atomo.qtdChatDepoisTrunc, atomo.tipo, linhas)
        self.simbolosAtomo.append(s)
        atomo.indiceTabSimb = len(self.simbolosAtomo)
    def addNaTabela(self, a, entrada, linhas): self.add_na_tabela(a, entrada, linhas)
    def imprimirSimbolo(self, i):
        s = self.simbolosAtomo[i]
        print(f"Entrada: {s.entrada}, Codigo: {s.codigo}, Lexeme: {s.lexeme}, Linhas: {s.linhas}")
