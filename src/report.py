import os
import pandas as pd
import matplotlib.pyplot as plt

def gerar_tabela(resultados: list) -> pd.DataFrame:
    df = pd.DataFrame(resultados)
    os.makedirs("output", exist_ok=True)
    df.to_csv("output/resultados.csv", index=False)
    return df

def gerar_graficos(df: pd.DataFrame):
    os.makedirs("output/graficos", exist_ok=True)
    
    df.groupby("tecnica")["acuracia"].mean().plot(kind="bar", color="blue")
    plt.title("Acurácia por Técnica")
    plt.savefig("output/graficos/grafico_acuracia.png")
    plt.close()

    df.groupby("tecnica")["tokens_total"].mean().plot(kind="bar", color="red")
    plt.title("Custo de Tokens")
    plt.savefig("output/graficos/grafico_custo.png")
    plt.close()

def gerar_grafico_temperatura(resultados_temp: list):
    os.makedirs("output/graficos", exist_ok=True)
    df = pd.DataFrame(resultados_temp)
    df.plot(x="temperatura", y="consistencia", kind="line", marker="o")
    plt.title("Consistência por Temperatura")
    plt.savefig("output/graficos/grafico_temperatura.png")
    plt.close()

def recomendar(df: pd.DataFrame) -> dict:
    recomenda = {}
    for t in df["tarefa"].unique():
        melhor = df[df["tarefa"] == t].groupby("tecnica")["acuracia"].mean().idxmax()
        recomenda[t] = {"melhor_tecnica": melhor}
    return recomenda
