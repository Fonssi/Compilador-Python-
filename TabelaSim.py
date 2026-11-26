
class TabelSim:

    def __init__(self, simbolosAtomo=None):
        self.simbolosAtomo = simbolosAtomo if simbolosAtomo is not None else []

    # Pega informações do ÁTOMO, transforma em um Símbolo
    # e adiciona na Tabela de Símbolos.
    def addNaTabela(self, a, entrada, linhas):

        s = Simbolo(
            entrada,
            a.cod,
            a.tokens,
            a.qtdChatAntesTrunc,
            a.qtdChatDepoisTrunc,
            a.tipo,
            linhas
        )

        self.simbolosAtomo.append(s)

    def imprimirSimbolo(self, i):

        simbolo = self.simbolosAtomo[i]

        print(
            f"Entrada: {simbolo.entrada}, "
            f"Codigo: {simbolo.codigo}, "
            f"Lexeme: {simbolo.lexeme},"
        )

        print(
            f"QtdChatAntesTrunc: {simbolo.qtdChatAntesTrunc}, "
            f"QtdCharDepoisTrunc: {simbolo.qtdChatDepoisTrunc},"
        )

        print(
            f"TipoSimb: {simbolo.tipoSimb}, Linhas: {{",
            end=""
        )

        for j in range(len(simbolo.linhas)):
            print(f" {simbolo.linhas[j]} ", end="")

            if j >= 5:
                break

        print("}.")

        print("--------------------------------------------")
