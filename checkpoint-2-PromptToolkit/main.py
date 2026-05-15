from src import *
import json
import os


BASE_DIR = os.path.dirname(os.path.abspath(__file__))


def buscar_input(nome_tarefa, inputs):
    if nome_tarefa in inputs:
        return inputs[nome_tarefa]

    if "sumarizacao" in nome_tarefa and "sumarizacao" in inputs:
        return inputs["sumarizacao"]

    if "extracao" in nome_tarefa and "extracao_entidades" in inputs:
        return inputs["extracao_entidades"]

    if "code" in nome_tarefa and "code_review" in inputs:
        return inputs["code_review"]

    return []


def executar_tecnica(nome_tecnica, tarefa, texto_input, personas):
    if nome_tecnica == "zero_shot":
        prompt = zero_shot(tarefa, texto_input)
        system_prompt = None

    elif nome_tecnica == "few_shot":
        prompt = few_shot(
            tarefa,
            texto_input,
            tarefa["exemplos_fewshot"]
        )
        system_prompt = None

    elif nome_tecnica == "chain_of_thought":
        prompt = chain_of_thought(
            tarefa,
            texto_input,
            tarefa["passos_cot"]
        )
        system_prompt = None

    elif nome_tecnica == "role_prompting":
        system_prompt, prompt = role_prompting(
            tarefa,
            texto_input,
            tarefa["persona"]
        )

        if tarefa["persona"] in personas:
            system_prompt = personas[tarefa["persona"]]["system_prompt"]

    return prompt, system_prompt


def limpar_resposta(resposta):
    resposta_limpa = resposta.strip()

    if "{" in resposta_limpa and "}" in resposta_limpa:
        inicio = resposta_limpa.find("{")
        fim = resposta_limpa.rfind("}") + 1
        resposta_limpa = resposta_limpa[inicio:fim]

    elif "POSITIVO" in resposta_limpa:
        resposta_limpa = "POSITIVO"

    elif "NEGATIVO" in resposta_limpa:
        resposta_limpa = "NEGATIVO"

    elif "MISTO" in resposta_limpa:
        resposta_limpa = "MISTO"

    elif "NEUTRO" in resposta_limpa:
        resposta_limpa = "NEUTRO"

    return resposta_limpa


def nome_tecnica_formatado(tecnica):
    nomes = {
        "zero_shot": "Zero-Shot",
        "few_shot": "Few-Shot",
        "chain_of_thought": "Chain-of-Thought",
        "role_prompting": "Role Prompting"
    }

    return nomes.get(tecnica, tecnica)


def main():
    with open(
        os.path.join(BASE_DIR, "prompts", "system_prompts.json"),
        "r",
        encoding="utf-8"
    ) as arquivo:
        personas = json.load(arquivo)

    with open(
        os.path.join(BASE_DIR, "data", "inputs.json"),
        "r",
        encoding="utf-8"
    ) as arquivo:
        inputs = json.load(arquivo)

    client = LLMClient()

    print("=" * 70)
    print("PROMPT TOOLKIT — Checkpoint 02")
    print("Domínio:", DOMINIO)
    print("Modelo:", client.model)
    print("Status Ollama: pronto")
    print("=" * 70)

    resultados = []

    tecnicas = [
        "zero_shot",
        "few_shot",
        "chain_of_thought",
        "role_prompting"
    ]

    for tarefa in TAREFAS:
        nome_tarefa = tarefa["nome"]
        casos = buscar_input(nome_tarefa, inputs)[:5]

        print("\n" + "-" * 60)
        print(f"Tarefa: {nome_tarefa} ({tarefa['tipo']})")
        print(f"Inputs de teste: {len(casos)}")
        print("-" * 60)

        for tecnica in tecnicas:
            print(f"\nTécnica: {nome_tecnica_formatado(tecnica)}")

            for indice, caso in enumerate(casos, start=1):
                texto_input = caso.get("input", caso.get("codigo", ""))

                esperado = (
                    caso.get("esperado")
                    or caso.get("esperado_conter")
                    or caso.get("bugs_esperados")
                )

                prompt, system_prompt = executar_tecnica(
                    tecnica,
                    tarefa,
                    texto_input,
                    personas
                )

                resultado = client.chat(
                    prompt=prompt,
                    system_prompt=system_prompt,
                    temperature=0.1,
                    max_tokens=200
                )

                resposta_limpa = limpar_resposta(resultado["resposta"])

                avaliacao = avaliar_acuracia(
                    resposta_limpa,
                    esperado
                )

                linha = {
                    "tarefa": nome_tarefa,
                    "tecnica": nome_tecnica_formatado(tecnica),
                    "input_resumo": texto_input[:55].replace("\n", " "),
                    "resposta_resumo": resposta_limpa[:80].replace("\n", " "),
                    "acuracia": avaliacao["acuracia"],
                    "tokens_prompt": resultado["tokens_prompt"],
                    "tokens_resposta": resultado["tokens_resposta"],
                    "tempo_ms": resultado["tempo_ms"]
                }

                resultados.append(linha)

                status = "OK" if avaliacao["acuracia"] > 0 else "ERRO"

                print(
                    f"[{indice}] {status} | "
                    f"acc={avaliacao['acuracia']:.0%} | "
                    f"{resultado['tokens_prompt']}+"
                    f"{resultado['tokens_resposta']} tok | "
                    f"{resultado['tempo_ms']}ms"
                )

                print("INPUT:")
                print(texto_input)
                print()

                print("RESPOSTA:")
                print(resposta_limpa)
                print()

                print("ACURACIA:", avaliacao["acuracia"])
                print("-" * 40)

    print("\n" + "=" * 70)
    print("GERANDO RELATÓRIO...")
    print("=" * 70)

    df = gerar_tabela(resultados)

    grafico_acuracia(df)
    grafico_custo(df)

    primeiro_input = buscar_input(
        TAREFAS[0]["nome"],
        inputs
    )[0]

    texto_teste = primeiro_input.get(
        "input",
        primeiro_input.get("codigo", "")
    )

    melhor_prompt = zero_shot(
        TAREFAS[0],
        texto_teste
    )

    print("\nTeste de temperatura...")

    resultados_temp = testar_temperatura(
        client,
        melhor_prompt
    )

    grafico_temperatura(resultados_temp)

    recomendacoes = recomendar(df)

    imprimir_relatorio(
        df,
        recomendacoes,
        resultados_temp
    )

    print("\nFinalizado")
    print("CSV salvo em: output/resultados.csv")
    print("Gráficos salvos em: output/graficos/")


main()