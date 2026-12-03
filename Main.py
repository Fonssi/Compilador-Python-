from pathlib import Path
from AnaliseLexica import AnaliseLexica
from AnaliseSintatica import AnaliseSintatica
from TabelaSim import TabelSim
from TabelaSimRes import TabelSimRes

def main():
    # Localiza o arquivo de teste a partir da pasta deste programa.
    pasta = Path(__file__).resolve().parent
    arquivo = pasta / "BigHole2026-2_TesteExtenso.262"
    if not arquivo.is_file():
        raise FileNotFoundError(f"Arquivo de teste não encontrado: {arquivo}")

    # Cria os objetos responsaveis pelas analises e pelas tabelas.
    lex = AnaliseLexica()
    sin = AnaliseSintatica(str(arquivo), lex)
    tabela_res = TabelSimRes()
    tabela_sim = TabelSim()

    # Executa a leitura lexica e preenche a tabela de simbolos.
    sin.leArquivo(tabela_res)
    sin.adicionaTABSIMB(tabela_sim, tabela_res)

    # Salva os relatorios usando o nome base do arquivo-fonte.
    base = arquivo.with_suffix("")
    sin.relatorioTAB(str(base), tabela_sim)
    sin.relatorioLEX(str(base), tabela_sim)

    # Exibe um resumo do processamento realizado.
    print(f"Teste processado: {arquivo.name}")
    print(f"Tokens reconhecidos: {len(lex.getAtomosLex())}")
    print(f"Entradas na tabela de símbolos: {len(tabela_sim.getSimbolosAtomo())}")
    print(f"Relatórios gerados: {base.name}.TAB e {base.name}.LEX")

if __name__ == "__main__":
    main()
