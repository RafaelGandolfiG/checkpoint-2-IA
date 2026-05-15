import pandas as pd
import matplotlib.pyplot as plt
import os


OUTPUT_DIR = "output"
GRAFICOS_DIR = os.path.join(OUTPUT_DIR, "graficos")


def criar_pastas():
    os.makedirs(GRAFICOS_DIR, exist_ok=True)


def gerar_tabela(resultados):
    criar_pastas()

    df = pd.DataFrame(resultados)

    colunas = [
        "tarefa",
        "tecnica",
        "input_resumo",
        "resposta_resumo",
        "acuracia",
        "tokens_prompt",
        "tokens_resposta",
        "tempo_ms"
    ]

    df = df[colunas]

    caminho = os.path.join(OUTPUT_DIR, "resultados.csv")

    df.to_csv(
        caminho,
        index=False,
        encoding="utf-8-sig"
    )

    print(f"📊 Tabela salva em: {caminho}")

    return df


def grafico_acuracia(resultados):
    criar_pastas()

    if isinstance(resultados, pd.DataFrame):
        df = resultados
    else:
        df = pd.DataFrame(resultados)

    pivot = df.pivot_table(
        index="tarefa",
        columns="tecnica",
        values="acuracia",
        aggfunc="mean"
    )

    ax = pivot.plot(
        kind="bar",
        figsize=(14, 6),
        width=0.75
    )

    ax.set_title(
        "Acurácia por Técnica × Tarefa",
        fontsize=18,
        fontweight="bold",
        pad=20
    )

    ax.set_xlabel("Tarefa", fontsize=12)
    ax.set_ylabel("Acurácia Média", fontsize=12)
    ax.set_ylim(0, 1.1)

    ax.legend(
        title="Técnica",
        fontsize=10
    )

    ax.set_xticklabels(
        ax.get_xticklabels(),
        rotation=15,
        ha="right"
    )

    plt.tight_layout()

    caminho = os.path.join(
        GRAFICOS_DIR,
        "acuracia_por_tecnica.png"
    )

    plt.savefig(
        caminho,
        dpi=150,
        bbox_inches="tight"
    )

    plt.close()

    print(f"📈 Gráfico salvo: {caminho}")


def grafico_custo(resultados):
    criar_pastas()

    if isinstance(resultados, pd.DataFrame):
        df = resultados
    else:
        df = pd.DataFrame(resultados)

    custo = df.groupby("tecnica")[
        ["tokens_prompt", "tokens_resposta"]
    ].mean()

    ax = custo.plot(
        kind="bar",
        stacked=True,
        figsize=(10, 6)
    )

    ax.set_title(
        "Custo Médio (Tokens) por Técnica",
        fontsize=18,
        fontweight="bold",
        pad=20
    )

    ax.set_xlabel("Técnica", fontsize=12)
    ax.set_ylabel("Tokens Médios", fontsize=12)

    ax.legend(
        ["Tokens Prompt", "Tokens Resposta"],
        fontsize=10
    )

    ax.set_xticklabels(
        ax.get_xticklabels(),
        rotation=15,
        ha="right"
    )

    plt.tight_layout()

    caminho = os.path.join(
        GRAFICOS_DIR,
        "custo_por_tecnica.png"
    )

    plt.savefig(
        caminho,
        dpi=150,
        bbox_inches="tight"
    )

    plt.close()

    print(f"📈 Gráfico salvo: {caminho}")


def grafico_temperatura(resultados):
    criar_pastas()

    temperaturas = list(resultados.keys())
    consistencias = []

    for temp in temperaturas:
        consistencias.append(
            resultados[temp]["consistencia"]
        )

    fig, ax = plt.subplots(figsize=(8, 5))

    barras = ax.bar(
        [str(t) for t in temperaturas],
        consistencias
    )

    for barra, valor in zip(barras, consistencias):
        ax.text(
            barra.get_x() + barra.get_width() / 2,
            barra.get_height() + 1,
            f"{valor:.0f}%",
            ha="center",
            fontweight="bold",
            fontsize=13
        )

    ax.set_title(
        "Consistência por Temperatura",
        fontsize=18,
        fontweight="bold",
        pad=20
    )

    ax.set_xlabel("Temperatura", fontsize=12)
    ax.set_ylabel("Consistência (%)", fontsize=12)
    ax.set_ylim(0, 115)

    plt.tight_layout()

    caminho = os.path.join(
        GRAFICOS_DIR,
        "temperatura_consistencia.png"
    )

    plt.savefig(
        caminho,
        dpi=150,
        bbox_inches="tight"
    )

    plt.close()

    print(f"📈 Gráfico salvo: {caminho}")


def recomendar(resultados):
    if isinstance(resultados, pd.DataFrame):
        df = resultados
    else:
        df = pd.DataFrame(resultados)

    recomendacoes = {}

    tarefas = df["tarefa"].unique()

    for tarefa in tarefas:
        dados_tarefa = df[
            df["tarefa"] == tarefa
        ]

        resumo = dados_tarefa.groupby("tecnica").agg(
            acuracia_media=("acuracia", "mean"),
            tokens_medio=("tokens_prompt", "mean")
        )

        resumo = resumo.sort_values(
            by=["acuracia_media", "tokens_medio"],
            ascending=[False, True]
        )

        melhor_tecnica = resumo.index[0]
        melhor = resumo.iloc[0]

        recomendacoes[tarefa] = {
            "melhor_tecnica": melhor_tecnica,
            "acuracia": round(melhor["acuracia_media"], 2),
            "tokens": round(melhor["tokens_medio"]),
            "justificativa": (
                f"'{melhor_tecnica}' teve a maior acurácia "
                f"({melhor['acuracia_media']:.0%}) "
                f"com custo médio de {melhor['tokens_medio']:.0f} tokens."
            )
        }

    return recomendacoes


def imprimir_relatorio(df, recomendacoes, resultados_temp):
    print("\n" + "=" * 70)
    print("📊 RELATÓRIO DO PROMPT TOOLKIT")
    print("=" * 70)

    resumo = df.groupby(
        ["tarefa", "tecnica"]
    ).agg(
        acuracia=("acuracia", "mean"),
        tokens=("tokens_prompt", "mean")
    ).round(2)

    print("\n📋 Resumo por Tarefa × Técnica:")
    print(resumo.to_string())

    print("\n\n🏆 RECOMENDAÇÕES:")
    print("-" * 50)

    for tarefa, rec in recomendacoes.items():
        print(
            f"  {tarefa}: → "
            f"{rec['justificativa']}"
        )

    print("\n\n🌡️  TESTE DE TEMPERATURA:")
    print("-" * 50)

    for temp, dados in resultados_temp.items():
        print(
            f"  Temp {temp}: "
            f"{dados['consistencia']:.0f}% consistência"
        )

    print("\n" + "=" * 70)
    print("📁 Arquivos gerados em output/")
    print("=" * 70)