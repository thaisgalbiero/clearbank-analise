# ClearBank | Análise financeira com Python

**Thaís Sgalbiero** · Rocketseat · Análise de Dados e Inteligência de Negócios com IA

[Ver notebook executado](desafio-final.ipynb) · [Abrir no Colab](https://colab.research.google.com/github/thaisgalbiero/clearbank-analise/blob/main/desafio-final.ipynb) · [Baixar CSV](https://raw.githubusercontent.com/thaisgalbiero/clearbank-analise/main/transacoes.csv) · [Consultar JSON](relatorio.json)

O trimestre registrou **R$ 23.565,65 de saldo positivo** entre créditos e débitos de clientes fictícios. Fevereiro foi o único mês negativo. Uma compra de equipamento de R$ 11.000,00 respondeu por 96,4% das saídas do mês. Sem ela, o fluxo de fevereiro teria sido positivo em R$ 6.284,35.

| Mês | Lançamentos válidos | Créditos | Débitos | Saldo |
|---|---:|---:|---:|---:|
| Janeiro de 2026 | 5 | R$ 17.000,00 | R$ 1.500,40 | R$ 15.499,60 |
| Fevereiro de 2026 | 5 | R$ 6.700,00 | R$ 11.415,65 | −R$ 4.715,65 |
| Março de 2026 | 5 | R$ 14.500,00 | R$ 1.718,30 | R$ 12.781,70 |
| **Trimestre** | **15** | **R$ 38.200,00** | **R$ 14.634,35** | **R$ 23.565,65** |

![Saldo mensal das transações de janeiro a março de 2026](grafico.png)

## Reprodução

O [notebook](desafio-final.ipynb) contém a solução completa e os resultados das células. A análise principal usa a biblioteca padrão do Python. O pandas faz uma conferência independente do agrupamento e o matplotlib gera o gráfico.

**Google Colab** — Abra o notebook pelo link acima, envie `transacoes.csv` pelo painel **Arquivos** e selecione **Ambiente de execução → Executar tudo**. O notebook dispensa o envio dos arquivos Python.

**Jupyter local** — Use Python 3.10 ou superior, com o CSV e o notebook na mesma pasta. Execute os comandos na raiz do projeto.

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
jupyter lab desafio-final.ipynb
```

No Windows, use `.venv\Scripts\activate` para ativar o ambiente. No Jupyter, execute todas as células na ordem apresentada.

**Terminal** — [main.py](main.py) executa a [análise nativa](analise_nativa.py) e permite conferir os cálculos com a [versão em pandas](analise_pandas.py).

```sh
# Análise com a biblioteca padrão
python main.py

# Comparar as duas versões após instalar as dependências
python main.py transacoes.csv --saida relatorio.json --conferir
```

## Dados e critérios

A base fictícia [transacoes.csv](transacoes.csv) foi preparada antes da execução. Cada registro contém `id`, `data`, `cliente_id`, `tipo`, `valor`, `descricao` e `categoria`. O arquivo usa UTF-8, separação por vírgula e ponto decimal.

- **Qualidade dos dados.** Das 26 linhas, 15 são válidas, 10 têm campos inconsistentes e uma repete um ID. O primeiro registro válido de cada ID prevalece. As 11 linhas descartadas incluem a duplicata.
- **Datas.** O relatório mostra a data mais antiga, a mais recente e os dias transcorridos até a execução. O agrupamento por ano e mês evita misturar dados de anos diferentes.
- **Métricas.** Cada mês inclui quantidade, créditos, débitos, saldo, média dos valores, maior e menor transação. As somas usam `Decimal`. O saldo mede o fluxo conjunto dos lançamentos, pois a base não registra saldos iniciais.
- **Revisão.** Os IDs 3 e 7 superam R$ 10.000,00. O ID 12, exatamente nesse valor, fica fora da lista. O alerta por valor orienta uma conferência e não comprova fraude.

## Testes e saídas

O notebook testa validações, data bissexta, meses em anos diferentes, duplicatas, arquivo ausente, base sem transações, centavos e limite estrito. A leitura do JSON gravado confirma a persistência. A versão com pandas compartilha a validação e compara os sete indicadores de cada mês com o cálculo nativo.

Para avaliar outro período, substitua apenas o CSV mantendo o mesmo esquema e execute as células em ordem. A seção final de interpretação descreve a base de exemplo. Os cálculos, `relatorio.json` e `grafico.png` refletem os dados processados na execução.
