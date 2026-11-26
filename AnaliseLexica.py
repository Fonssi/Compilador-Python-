import re
from Atomo import Atomo
from Tipo import Tipo

class AnaliseLexica:
    def __init__(self, atomos_lex=None):
        self.atomos_lex = atomos_lex if atomos_lex is not None else []
        self.palavras = []
    def setAtomosLex(self, itens): self.atomos_lex = itens
    def get_atomos_lex(self): return self.atomos_lex
    def getAtomosLex(self): return self.atomos_lex
    def get_palavras(self): return self.palavras
    def getPalavras(self): return self.palavras
    def setPalavras(self, itens): self.palavras = itens

    def tokenizar(self, texto, linha, tabela):
        # Comentários já são removidos pelo analisador de linhas.
        padrao = re.compile(r'"[^"\\n]*"|\'[A-Za-z]\'|(?:\d+\.\d+(?:[eE][+-]?\d+)?|\d+[eE][+-]?\d+)|\d+|[A-Za-z_ÁÉ][A-Za-z0-9_ÁÉ]*|:=|==|!=|<=|>=|[;,:?()\[\]{}+*/%#<>=-]')
        for m in padrao.finditer(texto):
            original = m.group(0)
            antes = len(original)
            token = original[:30]
            if len(original) > 30 and original.startswith('"'):
                token = original[:29] + '"'
            elif len(original) > 30:
                token = original[:30]
            low = token.lower()
            if low in tabela.palavrasReservadas:
                codigo = tabela.getCod(low); tipo = Tipo.VOID
            elif token.startswith('"'):
                codigo = "C04"; tipo = Tipo.STRING
            elif token.startswith("'"):
                codigo = "C05"; tipo = Tipo.CHC
            elif re.fullmatch(r"\d+", token):
                codigo = "C06"; tipo = Tipo.INT
            elif re.fullmatch(r"(?:\d+\.\d+(?:[eE][+-]?\d+)?|\d+[eE][+-]?\d+)", token):
                codigo = "C07"; tipo = Tipo.PFO
            else:
                codigo = "C01"; tipo = Tipo.VOID
            a = Atomo(tipo, token, codigo, 0, linha, antes, len(token))
            self.atomos_lex.append(a); self.palavras.append(token)
