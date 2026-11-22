class TabelSimRes:

    def __init__(self):
        # Cria uma tabela Hash para as palavras e símbolos reservados
        self.palavrasReservadas = {}

        # Lista de caracteres válidos
        self.caracteresValidos = []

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
		
		# Adiciona Delimitadores e Pontuadores
		self.palavrasReservadas["%"] = "B01"
		self.palavrasReservadas["["] = "B02"
		self.palavrasReservadas[""] = "B03"
		self.palavrasReservadas["]"] = "B04"
		self.palavrasReservadas[":"] = "B05"
		self.palavrasReservadas[":="] = "B06"
		self.palavrasReservadas[""] = "B07"
		self.palavrasReservadas["?"] = "B08"
		self.palavrasReservadas["["] = "B09"
		self.palavrasReservadas[""] = "B10"
		self.palavrasReservadas["{"] = "B11"
		self.palavrasReservadas["}"] = "B12"
		
		# Adiciona Operadores
		self.palavrasReservadas["-"] = "B13"
		self.palavrasReservadas["*"] = "B14"
		self.palavrasReservadas["/"] = "B15"
		self.palavrasReservadas["+"] = "B16"
		self.palavrasReservadas["!="] = "B17" # "!=" é igual a "#"
		self.palavrasReservadas["#"] = "B17"  # Por isso possuem o mesmo Cód
		self.palavrasReservadas["<"] = "B18"
		self.palavrasReservadas["<="] = "B19"
		self.palavrasReservadas["=="] = "B20"
		self.palavrasReservadas[">"] = "B21"
		self.palavrasReservadas[">="] = "B22"
		
		# Adicionando as palavras Vermelhas [esqueci oq significam
		self.palavrasReservadas["CONSCADEIA"] = "C01"
		self.palavrasReservadas["CONSCARACTER"] = "C02"
		self.palavrasReservadas["CONSINTEIRO"] = "C03"
		self.palavrasReservadas["CONSREAL"] = "C04"
		self.palavrasReservadas["NOMFUNCAO"] = "C05"
		self.palavrasReservadas["NOMPROGRAMA"] = "C06"
		self.palavrasReservadas["VARIAVEL"] = "C07"
		
		# Adicionando SubMáquinas ou sla oq seja isso
		# CORRIGIR
		self.palavrasReservadas["FILEPROGRAM"] = "D01"
		self.palavrasReservadas["COMMAND"] = "D02"
		self.palavrasReservadas["LOGICALEXP"] = "D03"
		self.palavrasReservadas["ARITMEXP"] = "D04"
		self.palavrasReservadas["UNARYEXP"] = "D05"
		
		# CARACTÉRES VÁLIDOS
		# Adiciona o alfabeto
		caracteresValidos.add['A']
		caracteresValidos.add['B']
		caracteresValidos.add['C']
		caracteresValidos.add['D']
		caracteresValidos.add['E']
		caracteresValidos.add['F']
		caracteresValidos.add['G']
		caracteresValidos.add['H']
		caracteresValidos.add['I']
		caracteresValidos.add['J']
		caracteresValidos.add['K']
		caracteresValidos.add['L']
		caracteresValidos.add['M']
		caracteresValidos.add['N']
		caracteresValidos.add['O']
		caracteresValidos.add['P']
		caracteresValidos.add['Q']
		caracteresValidos.add['R']
		caracteresValidos.add['S']
		caracteresValidos.add['T']
		caracteresValidos.add['U']
		caracteresValidos.add['V']
		caracteresValidos.add['W']
		caracteresValidos.add['X']
		caracteresValidos.add['Y']
		caracteresValidos.add['Z']
		
		
		# Adiciona letras com acento
		caracteresValidos.add['Á']
		caracteresValidos.add['É'] # REVISAR O RESTO

		
		# Adiciona números
		caracteresValidos.add['0']
		caracteresValidos.add['1']
		caracteresValidos.add['2']
		caracteresValidos.add['3']
		caracteresValidos.add['4']
		caracteresValidos.add['5']
		caracteresValidos.add['6']
		caracteresValidos.add['7']
		caracteresValidos.add['8']
		caracteresValidos.add['9']

		
		# Adiciona pontuações
		caracteresValidos.add['.']
		caracteresValidos.add[']']
		caracteresValidos.add['']
		caracteresValidos.add[':']
		
		
		# Adiciona delimitadores
		caracteresValidos.add['[']
		caracteresValidos.add['']
		caracteresValidos.add['[']
		caracteresValidos.add['']
		caracteresValidos.add['{']
		caracteresValidos.add['}']
		caracteresValidos.add['#']
		caracteresValidos.add['!']
		caracteresValidos.add['?']
		caracteresValidos.add['/']
		caracteresValidos.add['$']
		caracteresValidos.add['_']
		caracteresValidos.add['"']
		caracteresValidos.add['\'']


		# Adiciona operadores matemáticos
		caracteresValidos.add['-']
		caracteresValidos.add['*']
		caracteresValidos.add['+']
		caracteresValidos.add['=']
		caracteresValidos.add['%']
		caracteresValidos.add['<']
		caracteresValidos.add['>']
		caracteresValidos.add[']']
		
		# Espaço em Branco é um Caractere Válido!!
		caracteresValidos.add[' ']


def getCod(self, cod):
    # Retorna o código da palavra reservada
    return self.palavrasReservadas.get(cod)

# PARA CARACTERES VÁLIDOS

def valido(self, caractere):
    # Confere se o caractere é válido
    return caractere in self.caracteresValidos

# QUEM FAZ ISSO AQUI É A ANÁLISE LÉXICA
def confereInvalidos(self, atual):
    # Percorre um átomo e retira os caracteres inválidos
    resultado = ""

    for caractere in atual:
        if self.valido(caractere):
            resultado += caractere

    return resultado

# QUEM FAZ ISSO AQUI É A ANÁLISE LÉXICA
# PROCURA PALAVRA NA TABELA E DIZ SE ESTÁ PRESENTE NA LINGUAGEM

def confereTabela(self, teste):
    if self.reservado(teste):
        print()
        print(
            f"A Palavra {teste} está presente na tabela "
            f"e seu Cód é {self.getCod(teste)}"
        )
        return self.getCod(teste)

    else:
        print(f"A Palavra {teste} não encontrada mermao... Cê rodou!")
        return "SEM CÓDIGO"