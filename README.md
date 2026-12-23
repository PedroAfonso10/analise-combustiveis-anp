# Análise dos Preços de Combustíveis no Brasil (ANP — 1º Semestre/2026)

## Objetivo do projeto

Investigar o comportamento dos preços de combustíveis automotivos no Brasil entre **01/01/2026 e 30/06/2026**, identificando tendências temporais, diferenças regionais entre estados e capitais, dispersão de preços, diferença entre variantes (comum vs. aditivada/S10), impacto de bandeira (bandeirados vs. bandeira branca) e possíveis limitações amostrais da coleta.

## Fonte oficial e como obter os dados

Os dados são públicos e disponibilizados pela **Agência Nacional do Petróleo, Gás Natural e Biocombustíveis (ANP)** em conformidade com a política de dados abertos (Lei de Acesso à Informação — Lei nº 12.527/2011):

- **Portal oficial:** [Série Histórica de Preços de Combustíveis — ANP](https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/serie-historica-de-precos-de-combustiveis)
- **Como baixar diretamente:**
  1. Acesse o link oficial acima.
  2. Na seção de **Preços de Revenda — Combustíveis Automotivos**, baixe o arquivo CSV referente ao **1º semestre de 2026**.
  3. Salve o arquivo em `data/raw/precos_anp_2026_01.csv` (sem alterá-lo).
- **Volume original:** `422.412` registros e `16` colunas (`sep=";"`, decimal `","`).
- **Base processada:** `data/processed/precos_anp_2026_01_processado.csv` (`422.412` registros e `15` colunas).

## Perguntas que guiaram a análise

1. Como os preços médios e medianos de cada combustível evoluíram ao longo das semanas e dos meses nos seis meses analisados?
2. Quais estados apresentaram preços médios acima e abaixo da média nacional de cada combustível?
3. Em cada estado, quais foram os menores e maiores preços observados e qual foi a amplitude entre eles?
4. Qual foi a variação percentual do preço médio entre o início e o fim do recorte em cada estado e combustível?
5. Quais estados ou municípios apresentaram maior dispersão de preços para o mesmo combustível?
6. Existe diferença entre os preços praticados nas capitais e nos demais municípios de cada estado?
7. Qual é a diferença de preço entre as variantes de gasolina e de diesel disponíveis no arquivo (gasolina comum/aditivada e diesel comum/S10)?
8. Os preços diferem entre postos bandeirados e postos de bandeira branca?
9. Existem valores atípicos nos preços? Eles parecem representar situações reais ou possíveis problemas nos dados?
10. A quantidade de revendas pesquisadas varia entre estados e períodos, e essa variação pode afetar a interpretação das médias?

## Principais conclusões

- **Evolução temporal:** houve forte alta em **março e abril**, especialmente no **Diesel** (média de `R$ 6,10` em fev para `R$ 7,34` em abr) e **Diesel S10** (`R$ 6,15` para `R$ 7,47`), seguida de recuo parcial em maio e junho. O **Etanol** atingiu o pico em abril (`R$ 4,87`) e caiu para `R$ 4,45` em junho.
- **Diferenças regionais:** estados da região Norte (`AC`, `RR`, `AM`, `RO`) apresentaram as maiores médias de gasolina, enquanto `MG`, `PB`, `PI`, `SP` e `DF` ficaram abaixo da média nacional.
- **Variantes:** a **Gasolina Aditivada** custou em média **R$ 0,20/L** a mais que a Gasolina comum; o **Diesel S10** custou **R$ 0,13/L** a mais que o Diesel comum.
- **Bandeira:** postos **bandeirados** praticaram preços médios superiores aos de **bandeira branca** em todos os combustíveis líquidos (ex.: Gasolina Aditivada `R$ 6,82` vs. `R$ 6,61`; Etanol `R$ 4,78` vs. `R$ 4,60`). No GNV, as médias empataram em `R$ 4,54/m³`.
- **Qualidade e limitações:** não foram encontradas duplicatas nem preços inválidos; os extremos identificados via critério IQR (~0,17% no diesel e ~2,3%–3,0% nos demais) refletem variações regionais reais. A pesquisa semanal da ANP é amostral, portanto a variação no número de revendas pesquisadas por UF deve ser considerada na interpretação das médias.

## Visualizações

### Evolução mensal do preço médio por combustível
![Evolução mensal do preço médio por combustível](assets/01_evolucao_mensal.png)

### Preço médio por UF vs. média nacional — Gasolina
![Preço médio por UF vs. média nacional — Gasolina](assets/02_ranking_estados_gasolina.png)

### Distribuição de preços e extremos por produto
![Distribuição de preços e extremos por produto](assets/03_distribuicao_produtos.png)

### Postos bandeirados vs. bandeira branca
![Postos bandeirados vs. bandeira branca](assets/04_comparacao_bandeira.png)

## Estrutura do projeto

```text
analise-combustiveis-anp/
├── assets/                   # Imagens dos gráficos exibidos no README
├── data/
│   ├── raw/                  # CSV original da ANP (intocado)
│   └── processed/            # Base limpa e validada para análise
├── notebooks/
│   ├── 01_entendimento_dos_dados.ipynb
│   ├── 02_limpeza_e_preparacao.ipynb
│   ├── 03_analise_exploratoria.ipynb
│   └── 04_visualizacoes_e_conclusoes.ipynb
├── src/
│   ├── analysis/
│   │   └── analysis.py       # Funções reutilizáveis de análise (período, capitais, IQR)
│   └── visualization/
│       └── plots.py          # Funções reutilizáveis de visualização
├── tests/
│   └── test_analysis.py      # Testes unitários das funções de análise
├── requirements.txt
└── README.md
```

## Dicionário de colunas (base processada)

| Coluna | Tipo | Descrição |
|---|---|---|
| `regiao` | `str` | Sigla da macrorregião (`CO`, `N`, `NE`, `S`, `SE`) |
| `uf` | `str` | Sigla da Unidade Federativa (27 UFs) |
| `municipio` | `str` | Nome do município da revenda |
| `revenda` | `str` | Razão social do posto revendedor |
| `cnpj` | `str` | CNPJ do posto revendedor |
| `logradouro` | `str` | Endereço (rua, avenida, rodovia, etc.) |
| `numero` | `str` | Número do endereço |
| `complemento` | `str` | Complemento do endereço |
| `bairro` | `str` | Bairro da revenda |
| `cep` | `str` | Código Postal |
| `produto` | `str` | Combustível (`GASOLINA`, `GASOLINA ADITIVADA`, `ETANOL`, `DIESEL`, `DIESEL S10`, `GNV`) |
| `data_coleta` | `datetime` | Data da coleta do preço (`01/01/2026` a `30/06/2026`) |
| `valor_venda` | `float` | Preço de venda ao consumidor em reais |
| `unidade_medida` | `str` | `R$ / litro` (combustíveis líquidos) ou `R$ / m³` (GNV) |
| `bandeira` | `str` | Distribuidora da revenda ou `BRANCA` (sem bandeira) |

> **Nota:** a coluna original `Valor de Compra` foi removida na preparação por estar 100% vazia no arquivo da ANP (`422.412` nulos).

## Como executar em diferentes ambientes

### 1. Windows (PowerShell)
```powershell
git clone <url-do-repositorio>
cd analise-combustiveis-anp
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

### 2. Linux / macOS (Bash/Zsh)
```bash
git clone <url-do-repositorio>
cd analise-combustiveis-anp
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

### 3. Executar notebooks e testes
- **Notebooks:** abra no **VS Code** ou **Jupyter Lab** (`jupyter lab`), selecione o kernel `.venv` e execute na ordem (`01` → `04`).
- **Testes unitários:**
  ```bash
  python -m unittest discover -s tests -v
  ```
