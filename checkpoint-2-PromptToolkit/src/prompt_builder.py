def montar_prompt(instrucao, contexto="", input_dados="", formato_output=""):
    if instrucao == "":
        raise ValueError("Instrucao vazia")

    partes = []

    if contexto != "":
        partes.append("[Contexto]: " + contexto)

    partes.append("[Instrucao]: " + instrucao)

    if input_dados != "":
        partes.append("---\n[Input]:\n" + input_dados + "\n---")

    if formato_output != "":
        partes.append("[Formato de resposta]: " + formato_output)

    return "\n\n".join(partes)


def adicionar_exemplos(prompt, exemplos):
    bloco = "\n\nExemplos:"

    for exemplo in exemplos:
        bloco += '\nInput: "' + exemplo["input"] + '"'
        bloco += '\nOutput: "' + exemplo["output"] + '"\n'

    return prompt + bloco


def adicionar_cot(prompt, passos):
    bloco = "\n\nAnalise passo a passo:"

    for i, passo in enumerate(passos, 1):
        bloco += "\n" + str(i) + ". " + passo

    return prompt + bloco

