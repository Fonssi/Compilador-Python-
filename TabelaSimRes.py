class TabelSimRes:
    def __init__(self):
        words = ["boolean break character declarations else endDeclarations endFunction endFunctions endIf endProgram endWhile false functions funcType if integer paramType print program real return string true varType void while".split()]
        self.palavrasReservadas = {w.lower(): f"A{i:02d}" for i, w in enumerate(words[0], 1)}
        symbols = [";", ",", ":", ":=", "?", "(", ")", "[", "]", "{", "}", "+", "-", "*", "/", "%", "==", "!=", "#", "<", "<=", ">", ">="]
        self.palavrasReservadas.update({s: f"B{i:02d}" for i, s in enumerate(symbols, 1)})
        self.palavrasReservadas.update({
            "variable":"C01", "functionName":"C02", "programName":"C03",
            "stringConst":"C04", "charConst":"C05", "intConst":"C06", "realConst":"C07"
        })
        self.caracteresValidos = set("ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789.,;:()[]{}#!?/$ _\"'-*+=%<>$")

    def reservado(self, atomo):
        return atomo in self.palavrasReservadas or atomo.lower() in self.palavrasReservadas
    def getCod(self, token):
        return self.palavrasReservadas.get(token, self.palavrasReservadas.get(token.lower()))
    def get_cod(self, token): return self.getCod(token)
    def valido(self, caractere): return caractere in self.caracteresValidos
    def confereInvalidos(self, atual): return "".join(c for c in atual if self.valido(c))
