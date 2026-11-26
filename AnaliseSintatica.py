
class AnaliseSintatica:

    def __init__(self, arquivo, lex, texto_fonte):
        self.arquivo = arquivo
        self.lex = lex
        self.texto_fonte = texto_fonte

    # LE POR LINHA
    def le_arquivo(self, tabel):

        palavra = ""
        linha_atual = 1
        posicao = 0

        aspas = False
        comentario_geral = False

        with open(self.arquivo, "r", encoding="utf-8") as arquivo:

            for texto in arquivo:

                self.texto_fonte = texto.rstrip("\n").rstrip("\r")

                i = 0

                while i < len(self.texto_fonte):

                    atual = self.texto_fonte[i]

                    if aspas:

                        palavra += atual

                        tamanho_antes = len(palavra)

                        if tamanho_antes == 29:
                            atual = '"'
                            palavra += atual

                        if atual == '"':
                            self.lex.delimita_atomo(
                                palavra, posicao, tabel, linha_atual
                            )
                            posicao += 1
                            aspas = False

                    else:

                        if atual == '/':

                            self.lex.delimita_atomo(
                                palavra, posicao, tabel, linha_atual
                            )

                            if i + 1 < len(self.texto_fonte):

                                if self.texto_fonte[i + 1] == '/':
                                    break

                                elif self.texto_fonte[i + 1] == '*':
                                    comentario_geral = True

                        if atual == '"':

                            palavra += atual
                            aspas = True

                            tamanho_antes = len(palavra)

                        elif atual in [
                            ';', '(', ')', '[', ']', '{',
                            '}', '#', '%', ',', '?'
                        ]:

                            self.lex.delimita_atomo(
                                palavra, posicao, tabel, linha_atual
                            )
                            posicao += 1

                            palavra += atual

                            self.lex.delimita_atomo(
                                palavra, posicao, tabel, linha_atual
                            )

                            posicao += 1
                            tamanho_antes = len(palavra)

                        elif atual != ' ':

                            palavra += atual
                            tamanho_antes = len(palavra)

                        elif atual == ' ':

                            self.lex.delimita_atomo(
                                palavra, posicao, tabel, linha_atual
                            )

                            posicao += 1

                        if i == len(self.texto_fonte) - 1:

                            self.lex.delimita_atomo(
                                palavra, posicao, tabel, linha_atual
                            )

                            posicao += 1

                    i += 1

                linha_atual += 1

        print(self.lex.get_palavras())

    # ADICIONA ELEMENTOS NA TABELA DE SIMBOLOS
    def adiciona_TABSIMB(self, tabela, tabela_res, simbolos_atomo):

        tabela.set_simbolos_atomo(simbolos_atomo)

        ta_na_tabela = True

        for atomo in self.lex.get_atomos_lex():

            if not tabela_res.reservado(atomo.get_tokens()):

                linha = [atomo.get_linha()]

                tabela.add_na_tabela(
                    atomo,
                    atomo.get_linha(),
                    linha
                )

                print("primeiro simbolo adicionado\n")

    # GERA RELATÓRIO .TAB
    def relatorio_TAB(self, nome_arq, tabela):

        nome_arq = nome_arq + ".TAB"

        cabecalho = (
            "Código de Equipe: 01"
            "\nComponentes:\n"
            "\tJoão Pereira Paulo de Araújo;\tjoao.santos6@aln.senaicimatec.edu.br;\t(71) 99227-7943;\n"
            "\tLuccas Pereira de Pino;\tluccas.pino@aln.senaicimatec.edu.br;\t(71) 99903-8453\n"
            "\tMilton Kiefer de Albuquerque Mello;\tmilton.mello@aln.senaicimatec.edu.br;\t(71) 99247-8410\n"
            "\tPedro Henrique Araújo Fonseca;\tpedro.f@aln.senaicimatec.edu.br;\t71 99936-2268\n\n"
            "RELATÓRIO TABELA DE SIMBOLOS. Texto Fonte analisado: "
            + nome_arq + "\n\n"
        )

        with open(nome_arq, "w", encoding="utf-8") as w:

            w.write(cabecalho)

            for simbolo in tabela.get_simbolos_atomo():

                w.write(
                    f"Entrada: {simbolo.get_entrada()}, "
                    f"Codigo: {simbolo.get_codigo()}, "
                    f"Lexeme: {simbolo.get_lexeme()},\n"
                )

                w.write(
                    f"QtdChatAntesTrunc: {simbolo.get_qtd_chat_antes_trunc()}, "
                    f"QtdCharDepoisTrunc: {simbolo.get_qtd_char_depois_trunc()},\n"
                )

                w.write(
                    f"TipoSimb: {simbolo.get_tipo_simb()}, Linhas: {{"
                )

                for j, linha in enumerate(simbolo.get_linhas()):

                    w.write(f" {linha} ")

                    if j >= 5:
                        break

                w.write("}.\n")
                w.write("--------------------------------------------\n")

    # GERA RELATÓRIO .LEX
def relatorio_LEX(self, nome_arq, tabela):

    nome_arq = nome_arq + ".LEX"

    cabecalho = (
        "Código da Equipe: 01\n"
        "Componentes:\n"
        "João Pereira Paulo de Araújo; joao.araujo6@aln.senaicimatec.edu.br; (71)98159-2014\n"
        "Pedro Fonseca Medrado; pedro.fonseca@aln.senaicimatec.edu.br; (71)98317-7541\n"
        "Ulisses Rodrigues Telles Veiga; ulisses.veiga@aln.senaicimatec.edu.br; (71)99670-1425\n"
        "Vinicius Sousa Fernandes; vinicius.fernandes@aln.senaicimatec.edu.br; (71)98604-8021\n\n"
        "RELATÓRIO DA TABELA DE SÍMBOLOS. "
        "Texto fonte analisado: " + nome_arq + "\n\n"
    )

    with open(nome_arq, "w", encoding="utf-8") as w:

        w.write(cabecalho)

        for simbolo in tabela.get_simbolos_atomo():

            # Formata as linhas em uma tupla
            linhas = ", ".join(
                str(linha) for linha in simbolo.get_linhas()
            )

            w.write(
                f"Entrada: {simbolo.get_entrada()}, "
                f"Código: {simbolo.get_codigo()}, "
                f"Lexeme: {simbolo.get_lexeme()}, "
                f"QtdCharsAntesTrunc: {simbolo.get_qtd_chat_antes_trunc()}, "
                f"QtdCharDepoisTrunc: {simbolo.get_qtd_char_depois_trunc()}, "
                f"TipoSimb: {simbolo.get_tipo_simb()}, "
                f"Linhas: ({linhas}).\n"
            )

            w.write("----------------------------------------------------------------\n")
