from src.prompt_builder import (
    montar_prompt,
    adicionar_exemplos,
    adicionar_cot
)


def zero_shot(tarefa, input_texto):

    prompt = montar_prompt(
        instrucao=tarefa["instrucao"],
        contexto=f"Domínio: {tarefa.get('dominio', '')}",
        input_dados=input_texto,
        formato_output=tarefa["formato_output"]
    )

    return prompt


def few_shot(tarefa, input_texto, exemplos):

    prompt = montar_prompt(
        instrucao=tarefa["instrucao"],
        contexto=f"Domínio: {tarefa.get('dominio', '')}",
        input_dados=input_texto,
        formato_output=tarefa["formato_output"]
    )

    prompt = adicionar_exemplos(prompt, exemplos)

    return prompt


def chain_of_thought(tarefa, input_texto, passos):

    prompt = montar_prompt(
        instrucao=tarefa["instrucao"],
        contexto=f"Domínio: {tarefa.get('dominio', '')}",
        input_dados=input_texto,
        formato_output=tarefa["formato_output"]
    )

    prompt = adicionar_cot(prompt, passos)

    return prompt


def role_prompting(tarefa, input_texto, persona):

    prompt = montar_prompt(
        instrucao=tarefa["instrucao"],
        contexto=f"Domínio: {tarefa.get('dominio', '')}",
        input_dados=input_texto,
        formato_output=tarefa["formato_output"]
    )

    system_prompt = (
        f"Você é um especialista em {persona}. "
        f"Responda de forma profissional e objetiva."
    )

    return system_prompt, prompt