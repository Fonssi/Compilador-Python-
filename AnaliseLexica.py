class AnaliseLexica:

    def __init__(self, atomos_lex):
        self.atomos_lex = atomos_lex
        self.palavras = []

    def delimita_atomo(self, palavra, posicao, tabel, linha_atual):
        tamanho_antes = len(palavra)

        palavra = self.truncamento(palavra)

        self.cria_atomo(
            palavra,
            posicao,
            linha_atual,
            tabel,
            tamanho_antes,
            len(palavra)
        )

        palavra = ""

        tamanho_antes = 0
        posicao += 1

    def cria_atomo(self, palavra, posicao, linha, tabel,
                   tamanho_antes, tamanho_depois):

        atomo = palavra.upper()

        atomo = tabel.confere_invalidos(atomo)

        self.palavras.append(atomo)

        padrao_char = r"'[A-Z]'"
        padrao_real = r"\d+\.\d+([E][-+]?\d+)?"
        padrao_variavel = r"[\w_]+"
        padrao_nom_programa = r"[A-Z]+\d*"
        underline = r"_+"

        padrao_string = r'"[^"]*"'
        padrao_int = r"\d+$"

        if tabel.reservado(atomo):

            a = Atomo()
            a.tokens = atomo
            a.cod = tabel.get_cod(atomo)
            a.tipo = Tipo.VOI
            a.linha = linha
            a.indice_tab_simb = 0

            a.qtd_chat_antes_trunc = tamanho_antes
            a.qtd_chat_depois_trunc = tamanho_depois

            self.atomos_lex.append(a)

        elif self.encontra_padrao(atomo, padrao_string):

            a = Atomo()
            a.tokens = atomo
            a.cod = tabel.get_cod("CONSCADEIA")
            a.tipo = Tipo.STRING
            a.linha = linha
            a.indice_tab_simb = 0

            a.qtd_chat_antes_trunc = tamanho_antes
            a.qtd_chat_depois_trunc = tamanho_depois

            self.atomos_lex.append(a)

        elif self.encontra_padrao(atomo, padrao_char):

            a = Atomo()
            a.tokens = atomo
            a.cod = tabel.get_cod("CONSCARACTER")
            a.tipo = Tipo.CHC
            a.linha = linha
            a.indice_tab_simb = 0

            a.qtd_chat_antes_trunc = tamanho_antes
            a.qtd_chat_depois_trunc = tamanho_depois

            self.atomos_lex.append(a)

        elif self.encontra_padrao_string_completa(atomo, padrao_int, True):

            a = Atomo()
            a.tokens = atomo
            a.cod = tabel.get_cod("CONSINTEIRO")
            a.tipo = Tipo.INT
            a.linha = linha
            a.indice_tab_simb = 0

            a.qtd_chat_antes_trunc = tamanho_antes
            a.qtd_chat_depois_trunc = tamanho_depois

            self.atomos_lex.append(a)

        elif self.encontra_padrao_string_completa(atomo, padrao_real, True):

            a = Atomo()
            a.tokens = atomo
            a.cod = tabel.get_cod("CONSREAL")
            a.tipo = Tipo.PFO
            a.linha = linha
            a.indice_tab_simb = 0

            a.qtd_chat_antes_trunc = tamanho_antes
            a.qtd_chat_depois_trunc = tamanho_depois

            self.atomos_lex.append(a)

        elif self.encontra_padrao(atomo, padrao_variavel):

            a = Atomo()
            a.tokens = atomo
            a.cod = tabel.get_cod("VARIAVEL")
            a.tipo = Tipo.VOI
            a.linha = linha
            a.indice_tab_simb = 0

            a.qtd_chat_antes_trunc = tamanho_antes
            a.qtd_chat_depois_trunc = tamanho_depois

            self.atomos_lex.append(a)

        print(atomo)

    def truncamento(self, palavra):

        if len(palavra) >= 30:

            if palavra[0] == '"':
                palavra = palavra[:29] + '"'
                return palavra

            else:
                return palavra[:30]

        return palavra

    @staticmethod
    def encontra_padrao(palavra, padrao_atual):

        if re.search(padrao_atual, palavra):
            print("\nO padrão foi encontrado\n")
            return True

        return False

    @staticmethod
    def encontra_padrao_string(texto, padrao_atual):

        resultado = re.search(padrao_atual, texto)

        if resultado:
            print("\nO padrão de STRING foi encontrado\n")
            return resultado.group()

        return None

    @staticmethod
    def encontra_padrao_string_completa(palavra, padrao_int, string_toda):

        if string_toda:
            palavras = palavra.split()

            for word in palavras:
                if re.fullmatch(padrao_int, word):
                    print("\nO padrão de INT foi encontrado\n")
                    return True
                else:
                    return False

            return True

        return False
