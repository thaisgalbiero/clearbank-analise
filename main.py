"""Executa a análise no terminal e, opcionalmente, confere os dados com pandas."""
from argparse import ArgumentParser
from pathlib import Path

from analise_nativa import executar


def main():
    parser = ArgumentParser(description="Gera o relatório mensal de transações da ClearBank.")
    parser.add_argument("csv", type=Path, nargs="?", default=Path("transacoes.csv"),
                        help="Arquivo de entrada. Por padrão, usa transacoes.csv.")
    parser.add_argument("--saida", type=Path, default=Path("relatorio.json"))
    parser.add_argument("--conferir", action="store_true", help="Valida os indicadores com pandas.")
    args = parser.parse_args()
    if args.csv.resolve() == args.saida.resolve():
        parser.error("Escolha um destino diferente do CSV de entrada.")

    relatorio = executar(args.csv, args.saida)
    if relatorio is None:
        return 1
    if args.conferir:
        try:
            from analise_pandas import analisar_pandas
            meses, invalidas, duplicadas = analisar_pandas(args.csv)
        except (ImportError, OSError, ValueError) as erro:
            parser.error(f"Conferência com pandas indisponível. {erro}")

        nativo = relatorio["resumo_mensal"]
        if (invalidas, duplicadas) != (relatorio["total_transacoes_invalidas"],
                                      relatorio["total_duplicadas"]):
            parser.error("As contagens de descartes não coincidem.")
        if set(meses) != set(nativo):
            parser.error("As duas versões identificaram meses diferentes.")
        for mes, indicadores in meses.items():
            for chave, valor in indicadores.items():
                if nativo[mes][chave] != valor:
                    parser.error(f"Divergência em {mes}, indicador {chave}.")
        print(f"Conferência com pandas concluída em {len(meses)} meses.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
