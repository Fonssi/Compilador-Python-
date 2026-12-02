import re

# Coordena a leitura do fonte, a tabela de simbolos e os relatorios.
class AnaliseSintatica:
    def __init__(self, arquivo, lex, texto_fonte=None):
        self.arquivo, self.lex, self.texto_fonte = arquivo, lex, texto_fonte

    def leArquivo(self, tabela):
        # Remove comentarios e envia o codigo limpo para o analisador lexico.
        em_bloco = False
        with open(self.arquivo, "r", encoding="utf-8") as f:
            for numero, linha in enumerate(f, 1):
                i = 0; limpa = ""; em_string = False
                # Analisa caractere a caractere, preservando texto dentro de strings.
                while i < len(linha):
                    if em_bloco:
                        fim = linha.find("*/", i)
                        if fim < 0: i = len(linha)
                        else: em_bloco = False; i = fim + 2
                    elif not em_string and linha.startswith("/*", i):
                        em_bloco = True; i += 2
                    elif not em_string and linha.startswith("//", i):
                        break
                    else:
                        c = linha[i]; limpa += c
                        if c == '"' and (i == 0 or linha[i-1] != "\\\\"): em_string = not em_string
                        i += 1
                self.lex.tokenizar(limpa, numero, tabela)
        if em_bloco: print("Aviso: comentário de bloco não foi fechado.")

    def le_arquivo(self, tabela): return self.leArquivo(tabela)
    def getLex(self): return self.lex

    def adicionaTABSIMB(self, tabela, tabela_res, simbolos_atomo=None):
        # Inicializa a tabela e registra cada atomo identificado.
        tabela.set_simbolos_atomo(simbolos_atomo if simbolos_atomo is not None else [])
        for a in self.lex.getAtomosLex():
            if a.cod.startswith("C"):
                tabela.add_na_tabela(a, len(tabela.getSimbolosAtomo()) + 1, [a.linha])

    def relatorioTAB(self, nome_arq, tabela):
        # Gera o arquivo .TAB com as entradas da tabela de simbolos.
        with open(nome_arq + ".TAB", "w", encoding="utf-8") as w:
            w.write("RELATÓRIO DA TABELA DE SÍMBOLOS\nTexto fonte analisado: " + self.arquivo + "\n\n")
            for s in tabela.get_simbolos_atomo():
                w.write(f"Entrada: {s.entrada}, Codigo: {s.codigo}, Lexeme: {s.lexeme},\n")
                w.write(f"QtdCharAntesTrunc: {s.qtdChatAntesTrunc}, QtdCharDepoisTrunc: {s.qtdCharDepoisTrunc},\n")
                w.write(f"TipoSimb: {s.tipoSimb}, Linhas: {s.linhas}.\n")
                w.write("-" * 60 + "\n")

    def relatorioLEX(self, nome_arq, tabela=None):
        # Gera o arquivo .LEX com o resultado completo da analise lexica.
        with open(nome_arq + ".LEX", "w", encoding="utf-8") as w:
            w.write("RELATÓRIO LÉXICO\nTexto fonte analisado: " + self.arquivo + "\n\n")
            for a in self.lex.getAtomosLex():
                w.write(f"Lexeme: {a.tokens}, Código: {a.cod}, Índice na tabela: {a.indiceTabSimb}, Linha: {a.linha}\n")
