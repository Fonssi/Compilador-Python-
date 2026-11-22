class TabelSimRes:

    def __init__(self):
        # Cria uma tabela para as palavras e símbolos reservados
        self.palavrasReservadas = {}

        # Adiciona palavras-chave
        self.palavrasReservadas["boolean"] = "A01"
        self.palavrasReservadas["break"] = "A02"
        self.palavrasReservadas["character"] = "A03"
        self.palavrasReservadas["declarations"] = "A04"
        self.palavrasReservadas["else"] = "A05"
        self.palavrasReservadas["endDeclarations"] = "A06"
        self.palavrasReservadas["endFunction"] = "A07"
        self.palavrasReservadas["endFunctions"] = "A08"
        self.palavrasReservadas["endIf"] = "A09"
        self.palavrasReservadas["endProgram"] = "A10"
        self.palavrasReservadas["endWhile"] = "A11"
        self.palavrasReservadas["false"] = "A12"
        self.palavrasReservadas["functions"] = "A13"
        self.palavrasReservadas["funcType"] = "A14"
        self.palavrasReservadas["if"] = "A15"
        self.palavrasReservadas["integer"] = "A16"
        self.palavrasReservadas["paramType"] = "A17"
        self.palavrasReservadas["print"] = "A18"
        self.palavrasReservadas["program"] = "A19"
        self.palavrasReservadas["real"] = "A20"
        self.palavrasReservadas["return"] = "A21"
        self.palavrasReservadas["string"] = "A22"
        self.palavrasReservadas["true"] = "A23"
        self.palavrasReservadas["varType"] = "A24"
        self.palavrasReservadas["void"] = "A25"
        self.palavrasReservadas["while"] = "A26"

        # Adiciona delimitadores e pontuadores
        self.palavrasReservadas[";"] = "B01"
        self.palavrasReservadas[","] = "B02"
        self.palavrasReservadas[":"] = "B03"
        self.palavrasReservadas[":="] = "B04"
        self.palavrasReservadas["?"] = "B05"
        self.palavrasReservadas["("] = "B06"
        self.palavrasReservadas[")"] = "B07"
        self.palavrasReservadas["["] = "B08"
        self.palavrasReservadas["]"] = "B09"
        self.palavrasReservadas["{"] = "B10"
        self.palavrasReservadas["}"] = "B11"
        self.palavrasReservadas["+"] = "B12"
        self.palavrasReservadas["-"] = "B13"
        self.palavrasReservadas["*"] = "B14"
        self.palavrasReservadas["/"] = "B15"
        self.palavrasReservadas["%"] = "B16"
        self.palavrasReservadas["=="] = "B17"
        self.palavrasReservadas["!="] = "B18"
        self.palavrasReservadas["#"] = "B18"
        self.palavrasReservadas["<"] = "B19"
        self.palavrasReservadas["<="] = "B20"
        self.palavrasReservadas[">"] = "B21"
        self.palavrasReservadas[">="] = "B22"

        # Adiciona identificadores da linguagem
        self.palavrasReservadas["variable"] = "C01"
        self.palavrasReservadas["functionName"] = "C02"
        self.palavrasReservadas["programName"] = "C03"
        self.palavrasReservadas["stringConst"] = "C04"
        self.palavrasReservadas["charConst"] = "C05"
        self.palavrasReservadas["intConst"] = "C06"
        self.palavrasReservadas["realConst"] = "C07"

        # Adiciona submáquinas (tem que ve com osvaldo)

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

