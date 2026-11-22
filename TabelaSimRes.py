class TabelSimRes:

    def __init__(self):
        # Cria uma tabela para as palavras e símbolos reservados
        self.palavrasReservadas = {}

        # Adiciona palavras-chave
        self.palavrasReservadas["CADEIA"] = "A01"
        self.palavrasReservadas["CARACTER"] = "A02"
        self.palavrasReservadas["DECLARACOES"] = "A03"
        self.palavrasReservadas["ENQUANTO"] = "A04"
        self.palavrasReservadas["FALSE"] = "A05"
        self.palavrasReservadas["FIMDECLARACOES"] = "A06"
        self.palavrasReservadas["FIMENQUANTO"] = "A07"
        self.palavrasReservadas["FIMFUNC"] = "A08"
        self.palavrasReservadas["FIMFUNCOES"] = "A09"
        self.palavrasReservadas["FIMPROGRAMA"] = "A10"
        self.palavrasReservadas["FIMSE"] = "A11"
        self.palavrasReservadas["FUNCOES"] = "A12"
        self.palavrasReservadas["IMPRIME"] = "A13"

        self.palavrasReservadas["INTEIRO"] = "A14"
        self.palavrasReservadas["LOGICO"] = "A15"
        self.palavrasReservadas["PAUSA"] = "A16"
        self.palavrasReservadas["PROGRAMA"] = "A17"
        self.palavrasReservadas["REAL"] = "A18"
        self.palavrasReservadas["RETORNA"] = "A19"
        self.palavrasReservadas["SE"] = "A20"
        self.palavrasReservadas["SENAO"] = "A21"
        self.palavrasReservadas["TIPOFUNC"] = "A22"
        self.palavrasReservadas["TIPOPARAM"] = "A23"
        self.palavrasReservadas["TIPOVAR"] = "A24"
        self.palavrasReservadas["TRUE"] = "A25"
        self.palavrasReservadas["VAZIO"] = "A26"

        # Adiciona delimitadores e pontuadores
        self.palavrasReservadas["%"] = "B01"
        self.palavrasReservadas["("] = "B02"
        self.palavrasReservadas[")"] = "B03"
        self.palavrasReservadas[","] = "B04"
        self.palavrasReservadas[":"] = "B05"
        self.palavrasReservadas[":="] = "B06"
        self.palavrasReservadas[";"] = "B07"
        self.palavrasReservadas["?"] = "B08"
        self.palavrasReservadas["["] = "B09"
        self.palavrasReservadas["]"] = "B10"
        self.palavrasReservadas["{"] = "B11"
        self.palavrasReservadas["}"] = "B12"

        # Adiciona operadores
        self.palavrasReservadas["-"] = "B13"
        self.palavrasReservadas["*"] = "B14"
        self.palavrasReservadas["/"] = "B15"
        self.palavrasReservadas["+"] = "B16"
        self.palavrasReservadas["!="] = "B17"
        self.palavrasReservadas["#"] = "B17"
        self.palavrasReservadas["<"] = "B18"
        self.palavrasReservadas["<="] = "B19"
        self.palavrasReservadas["=="] = "B20"
        self.palavrasReservadas[">"] = "B21"
        self.palavrasReservadas[">="] = "B22"

        # Adiciona átomos da linguagem
        self.palavrasReservadas["CONSCADEIA"] = "C01"
        self.palavrasReservadas["CONSCARACTER"] = "C02"
        self.palavrasReservadas["CONSINTEIRO"] = "C03"
        self.palavrasReservadas["CONSREAL"] = "C04"
        self.palavrasReservadas["NOMFUNCAO"] = "C05"
        self.palavrasReservadas["NOMPROGRAMA"] = "C06"
        self.palavrasReservadas["VARIAVEL"] = "C07"

        # Adiciona submáquinas
        self.palavrasReservadas["FILEPROGRAM"] = "D01"
        self.palavrasReservadas["COMMAND"] = "D02"
        self.palavrasReservadas["LOGICALEXP"] = "D03"
        self.palavrasReservadas["ARITMEXP"] = "D04"
        self.palavrasReservadas["UNARYEXP"] = "D05"

        # Caracteres válidos
        self.caracteresValidos = []

        # Adiciona o alfabeto
        for letra in "ABCDEFGHIJKLMNOPQRSTUVWXYZ":
            self.caracteresValidos.append(letra)

        # Adiciona letras com acento
        self.caracteresValidos.extend(["Á", "É"])

        # Adiciona números
        for numero in "0123456789":
            self.caracteresValidos.append(numero)

        # Adiciona pontuações
        self.caracteresValidos.extend([".", ",", ";", ":"])

        # Adiciona delimitadores
        self.caracteresValidos.extend([
            "(", ")", "[", "]", "{", "}",
            "#", "!", "?", "/", "$", "_",
            '"', "'"
        ])

        # Adiciona operadores matemáticos
        self.caracteresValidos.extend([
            "-", "*", "+", "=", "%", "<", ">"
        ])

        # Espaço em branco
        self.caracteresValidos.append(" ")

    # Para palavras e símbolos válidos

    def reservado(self, atomo):
        # Confere se a palavra está na tabela
        return atomo in self.palavrasReservadas

    def getCod(self, cod):
        # Retorna o código correspondente
        return self.palavrasReservadas.get(cod)

    # Para caracteres válidos

    def valido(self, caractere):
        # Confere se o caractere é válido
        return caractere in self.caracteresValidos

    # Remove caracteres inválidos de um átomo

    def confereInvalidos(self, atual):
        resultado = ""

        for caractere in atual:
            if self.valido(caractere):
                resultado += caractere

        return resultado

    # Procura palavra na tabela e verifica se está presente na linguagem

    def confereTabela(self, teste):

        if self.reservado(teste):
            print()
            print(
                f"A Palavra {teste} está presente na tabela "
                f"e seu Cód é {self.getCod(teste)}"
            )
            return self.getCod(teste)

        else:
            print(
                f"A Palavra {teste} não encontrada mermao... Cê rodou!"
            )
            return "SEM CÓDIGO"
