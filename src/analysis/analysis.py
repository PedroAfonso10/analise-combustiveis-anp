import pandas as pd

CAPITAIS_POR_UF = {
    'AC': 'RIO BRANCO', 'AL': 'MACEIO', 'AP': 'MACAPA', 'AM': 'MANAUS',
    'BA': 'SALVADOR', 'CE': 'FORTALEZA', 'DF': 'BRASILIA', 'ES': 'VITORIA',
    'GO': 'GOIANIA', 'MA': 'SAO LUIS', 'MT': 'CUIABA', 'MS': 'CAMPO GRANDE',
    'MG': 'BELO HORIZONTE', 'PA': 'BELEM', 'PB': 'JOAO PESSOA', 'PR': 'CURITIBA',
    'PE': 'RECIFE', 'PI': 'TERESINA', 'RJ': 'RIO DE JANEIRO', 'RN': 'NATAL',
    'RS': 'PORTO ALEGRE', 'RO': 'PORTO VELHO', 'RR': 'BOA VISTA',
    'SC': 'FLORIANOPOLIS', 'SP': 'SAO PAULO', 'SE': 'ARACAJU', 'TO': 'PALMAS',
}


def evolucao_preco(df: pd.DataFrame, freq: str) -> pd.DataFrame:
    """Agrupa valor_venda por período ('M', 'W', etc.) e produto."""
    periodo = df['data_coleta'].dt.to_period(freq)
    return (
        df.groupby([periodo, 'produto'])['valor_venda']
        .agg(media='mean', mediana='median', n_coletas='count')
        .round(2)
    )


def classificar_capital(df: pd.DataFrame) -> pd.Series:
    """Retorna 'Capital' ou 'Interior' comparando municipio com a capital da UF."""
    return df.apply(
        lambda r: 'Capital' if r['municipio'] == CAPITAIS_POR_UF.get(r['uf']) else 'Interior',
        axis=1,
    )


def detectar_outliers_iqr(grupo: pd.Series) -> pd.Series:
    """Identifica outliers usando o critério do intervalo interquartil (1,5 * IQR)."""
    q1 = grupo.quantile(0.25)
    q3 = grupo.quantile(0.75)
    iqr = q3 - q1
    return (grupo < q1 - 1.5 * iqr) | (grupo > q3 + 1.5 * iqr)
