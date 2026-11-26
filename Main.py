from pathlib import Path
from AnaliseLexica import AnaliseLexica
from AnaliseSintatica import AnaliseSintatica
from TabelaSim import TabelSim
from TabelaSimRes import TabelSimRes

def main():
    pasta = Path(__file__).resolve().parent
    arquivo = pasta / "BigHole2026-2_TesteExtenso.262"
    if not arquivo.is_file():
        raise FileNotFoundError(f"Arquivo de teste não encontrado: {arquivo}")
    lex = AnaliseLexica()
    sin = AnaliseSintatica(str(arquivo), lex)
    tabela_res = TabelSimRes()
    tabela_sim = TabelSim()
    sin.leArquivo(tabela_res)
    sin.adicionaTABSIMB(tabela_sim, tabela_res)
    base = arquivo.with_suffix("")
    sin.relatorioTAB(str(base), tabela_sim)
    sin.relatorioLEX(str(base), tabela_sim)
    print(f"Teste processado: {arquivo.name}")
    print(f"Tokens reconhecidos: {len(lex.getAtomosLex())}")
    print(f"Entradas na tabela de símbolos: {len(tabela_sim.getSimbolosAtomo())}")
    print(f"Relatórios gerados: {base.name}.TAB e {base.name}.LEX")

if __name__ == "__main__":
    main()
