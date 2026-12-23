import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import pandas as pd
import seaborn as sns


def configurar_estilo() -> None:
    """Define estilo padrão dos gráficos."""
    sns.set_theme(style='whitegrid', context='notebook')
    plt.rcParams['figure.figsize'] = (10, 5)
    plt.rcParams['axes.spines.top'] = False
    plt.rcParams['axes.spines.right'] = False


def _formatar_reais(ax, axis: str = 'y') -> None:
    """Formata o eixo numérico em reais (R$ X,XX)."""
    fmt = mticker.FuncFormatter(lambda x, _: f'R$ {x:.2f}'.replace('.', ','))
    if axis == 'x':
        ax.xaxis.set_major_formatter(fmt)
    else:
        ax.yaxis.set_major_formatter(fmt)


def plotar_evolucao_mensal(df: pd.DataFrame) -> None:
    """Plota evolução da média mensal de preços por combustível."""
    mensal = (
        df.assign(mes=df['data_coleta'].dt.to_period('M').astype(str))
        .groupby(['mes', 'produto'])['valor_venda']
        .mean()
        .reset_index()
    )
    fig, ax = plt.subplots(figsize=(11, 5.5))
    sns.lineplot(data=mensal, x='mes', y='valor_venda', hue='produto', marker='o', linewidth=2, ax=ax)
    ax.set_title('Evolução mensal do preço médio por combustível (jan–jun/2026)', fontweight='bold', pad=12)
    ax.set_xlabel('Mês')
    ax.set_ylabel('Preço médio (R$)')
    _formatar_reais(ax, axis='y')
    ax.legend(title='Produto', bbox_to_anchor=(1.02, 1), loc='upper left', frameon=False)
    plt.tight_layout()
    plt.show()


def plotar_ranking_estados(df: pd.DataFrame, produto: str = 'GASOLINA') -> None:
    """Plota preço médio por UF comparado à média nacional para um produto."""
    sub = df[df['produto'] == produto]
    ranking = sub.groupby('uf')['valor_venda'].mean().sort_values()
    media_nacional = ranking.mean()
    cores = ['#C85A32' if v > media_nacional else '#2B7A78' for v in ranking.values]

    fig, ax = plt.subplots(figsize=(10.5, 7.5))
    bars = ax.barh(ranking.index, ranking.values, color=cores, height=0.72, edgecolor='none')
    ax.axvline(
        media_nacional,
        color='#222222',
        linestyle='--',
        linewidth=1.4,
        label=f'Média nacional: R$ {media_nacional:.2f}'.replace('.', ','),
    )

    for bar, val in zip(bars, ranking.values):
        ax.text(
            val + 0.04,
            bar.get_y() + bar.get_height() / 2,
            f'R$ {val:.2f}'.replace('.', ','),
            va='center',
            ha='left',
            fontsize=8.5,
            color='#333333',
        )

    ax.set_xlim(0, ranking.max() * 1.13)
    ax.grid(axis='y', visible=False)
    ax.grid(axis='x', linestyle=':', alpha=0.5)
    _formatar_reais(ax, axis='x')
    ax.set_title(
        f'Preço médio por UF vs. média nacional — {produto}',
        fontweight='bold',
        loc='left',
        pad=22,
    )
    ax.text(
        0, 1.015,
        'Laranja: acima da média nacional  |  Verde-azulado: abaixo da média nacional',
        transform=ax.transAxes,
        fontsize=9.5,
        color='#555555',
    )
    ax.set_xlabel('Preço médio')
    ax.set_ylabel('')
    ax.legend(loc='lower right', bbox_to_anchor=(1.0, 1.01), frameon=False)
    plt.tight_layout()
    plt.show()


def plotar_distribuicao_produtos(df: pd.DataFrame) -> None:
    """Plota boxplot horizontal dos preços por produto para visualizar dispersão e extremos."""
    ordem = df.groupby('produto')['valor_venda'].median().sort_values(ascending=False).index.tolist()
    medianas = df.groupby('produto')['valor_venda'].median()

    fig, ax = plt.subplots(figsize=(11, 5.5))
    sns.boxplot(
        data=df,
        y='produto',
        x='valor_venda',
        order=ordem,
        color='#4C8CB5',
        width=0.55,
        flierprops={'marker': 'o', 'markersize': 2.5, 'alpha': 0.2, 'markerfacecolor': '#555555', 'markeredgewidth': 0},
        medianprops={'color': '#111111', 'linewidth': 1.8},
        ax=ax,
    )

    for idx, prod in enumerate(ordem):
        med = medianas[prod]
        ax.text(
            med,
            idx - 0.34,
            f'Mediana: R$ {med:.2f}'.replace('.', ','),
            ha='center',
            va='bottom',
            fontsize=8.5,
            color='#222222',
        )

    ax.grid(axis='y', visible=False)
    ax.grid(axis='x', linestyle=':', alpha=0.5)
    _formatar_reais(ax, axis='x')
    ax.set_title(
        'Distribuição de preços e extremos por produto (jan–jun/2026)',
        fontweight='bold',
        loc='left',
        pad=22,
    )
    ax.text(
        0, 1.015,
        'Demais combustíveis em R$/litro  |  GNV em R$/m³',
        transform=ax.transAxes,
        fontsize=9.5,
        color='#555555',
    )
    ax.set_xlabel('Valor de venda')
    ax.set_ylabel('')
    plt.tight_layout()
    plt.show()


def plotar_comparacao_bandeira(df: pd.DataFrame) -> None:
    """Compara preço médio entre postos bandeirados e bandeira branca."""
    dados = (
        df.assign(tipo_bandeira=df['bandeira'].apply(lambda b: 'Branca' if b == 'BRANCA' else 'Bandeirado'))
        .groupby(['produto', 'tipo_bandeira'])['valor_venda']
        .mean()
        .reset_index()
    )
    ordem = (
        dados[dados['tipo_bandeira'] == 'Bandeirado']
        .sort_values('valor_venda', ascending=False)['produto']
        .tolist()
    )

    fig, ax = plt.subplots(figsize=(11, 5.5))
    sns.barplot(
        data=dados,
        x='produto',
        y='valor_venda',
        hue='tipo_bandeira',
        order=ordem,
        palette={'Bandeirado': '#1F4E79', 'Branca': '#7FB3D5'},
        ax=ax,
    )

    for container in ax.containers:
        labels = [f'R$ {v:.2f}'.replace('.', ',') for v in container.datavalues]
        ax.bar_label(container, labels=labels, padding=3, fontsize=8.5, color='#222222')

    ax.set_ylim(0, dados['valor_venda'].max() * 1.15)
    ax.grid(axis='x', visible=False)
    ax.grid(axis='y', linestyle=':', alpha=0.5)
    _formatar_reais(ax, axis='y')
    ax.set_title(
        'Preço médio por combustível: postos bandeirados vs. bandeira branca',
        fontweight='bold',
        loc='left',
        pad=22,
    )
    ax.text(
        0, 1.015,
        'Bandeirados cobram mais em todos os combustíveis líquidos; GNV empata em R$ 4,54/m³',
        transform=ax.transAxes,
        fontsize=9.5,
        color='#555555',
    )
    ax.set_xlabel('')
    ax.set_ylabel('Preço médio')
    ax.legend(title='Tipo de posto', frameon=False)
    plt.tight_layout()
    plt.show()
