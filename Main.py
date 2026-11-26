
import os

def main():
    # Diretórios
    diretorio_atual = os.getcwd()

    diretorio_projeto = os.path.join(
        os.path.expanduser("~"),
        "Downloads",
        "Compilador_Perpertuum2024-1-main",
        "EQ03LEX"
    )

    # Entrada do nome do arquivo
    nome_arquivo = input(
        "Digite o nome do arquivo (ou caminho completo): "
    ).strip()

    # Caminhos possíveis
    nome_completo1 = os.path.join(
        diretorio_atual, nome_arquivo + ".241"
    )

    nome_completo2 = os.path.join(
        diretorio_projeto, nome_arquivo + ".241"
    )

    nome_completo3 = nome_arquivo + ".241"

    # Verificação dos arquivos
    if os.path.isfile(nome_completo3):
        arquivo4 = nome_completo3

    elif os.path.isfile(nome_completo1):
        arquivo4 = nome_completo1

    elif os.path.isfile(nome_completo2):
        arquivo4 = nome_completo2

    else:
        print(f"O arquivo '{nome_arquivo}' não foi encontrado.")
        return

    print(
        f"O arquivo '{nome_arquivo}' foi aberto e existe."
    )

    # Nome base do arquivo
    texto_fonte_base = os.path.splitext(
        os.path.basename(arquivo4)
    )[0]

    print("\n" + texto_fonte_base)

    texto_fonte = texto_fonte_base + ".241"

    # Inicialização das estruturas
    tabela_res = TabelSimRes()
    tabela_sim = TabelSim()

    lex = AnaliseLexica(None)
    sin = AnaliseSintatica(arquivo4, lex, None)

    palavras = []
    atomos_lex = []
    simbolos_atomo = []

    sin.getLex().setPalavras(palavras)
    lex.setAtomosLex(atomos_lex)

    try:
        # Leitura do arquivo
        sin.leArquivo(tabela_res)

        print("\nO Arquivo foi lido!\n")

        # Adiciona símbolos à tabela
        sin.adicionaTABSIMB(
            tabela_sim,
            tabela_res,
            simbolos_atomo
        )

        print(len(tabela_sim.getSimbolosAtomo()))

        # Teste de .TAB
        for i in range(
            len(tabela_sim.getSimbolosAtomo())
        ):
            print("\noi\n")
            tabela_sim.imprimirSimbolo(i)

        # Teste de .LEX
        for i in range(len(sin.getLex().getAtomosLex())):

            atomo = lex.getAtomosLex()[i]

            print(" ---------------")
            print("| > Tipo:", atomo.getTipo())
            print("| > Lexeme:", atomo.getTokens())
            print("| > Código:", atomo.getCod())
            print(
                "| > Indice na TabSimb:",
                atomo.getIndiceTabSimb()
            )
            print("| > Linha:", atomo.getLinha())
            print(
                "| > Tamanho Antes de Trunc.:",
                atomo.getQtdChatAntesTrunc()
            )
            print(
                "| > Tamanho Depois de Trunc.:",
                atomo.getQtdChatDepoisTrunc()
            )
            print(" ---------------")

        # Geração dos relatórios
        x = texto_fonte_base
        y = texto_fonte_base

        sin.relatorioTAB(x, tabela_sim)
        sin.relatorioLEX(y, tabela_sim)

    except Exception as e:
        print(e)

    print(
        "Relatórios .TAB e .LEX criados, "
        "programa será finalizado"
    )


if __name__ == "__main__":
    main()
