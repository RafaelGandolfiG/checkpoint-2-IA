import tiktoken
import time


encoder = tiktoken.get_encoding("cl100k_base")


def contar_tokens(texto):
    return len(encoder.encode(texto))


def medir_acuracia(resposta, esperado):
    resposta_limpa = resposta.strip().upper()

    if isinstance(esperado, str):
        return 1.0 if esperado.strip().upper() in resposta_limpa else 0.0

    if isinstance(esperado, dict):
        total = len(esperado)
        encontrados = 0

        for chave, valor in esperado.items():
            if str(valor).lower() in resposta.lower():
                encontrados += 1

        return encontrados / max(total, 1)

    if isinstance(esperado, list):
        resposta_lower = resposta.lower()
        encontrados = 0

        equivalencias = {
            "sql injection via f-string": [
                "sql",
                "injeção",
                "injection",
                "f-string"
            ],
            "comparação com none usando == ao invés de is": [
                "none",
                "==",
                "is"
            ],
            "sem type hints": [
                "type hints",
                "tipagem",
                "anotação"
            ],
            "ausência de tratamento de exceção": [
                "tratamento",
                "erro",
                "exceção",
                "exception"
            ]
        }

        for item in esperado:
            item_lower = str(item).lower()

            if item_lower in resposta_lower:
                encontrados += 1

            elif item_lower in equivalencias:
                palavras = equivalencias[item_lower]

                for palavra in palavras:
                    if palavra in resposta_lower:
                        encontrados += 1
                        break

            else:
                palavras = item_lower.split()
                acertos = 0

                for palavra in palavras:
                    if palavra in resposta_lower:
                        acertos += 1

                if acertos >= max(1, len(palavras) // 2):
                    encontrados += 1

        return encontrados / max(len(esperado), 1)

    return 0.0


def medir_consistencia(respostas):
    if not respostas:
        return 0.0

    normalizadas = []

    for resposta in respostas:
        normalizadas.append(
            resposta.strip().upper()[:50]
        )

    mais_comum = max(
        set(normalizadas),
        key=normalizadas.count
    )

    iguais = normalizadas.count(mais_comum)

    return iguais / len(normalizadas) * 100


def testar_temperatura(
    llm_client,
    prompt,
    system_prompt=None,
    temperaturas=None,
    repeticoes=5
):
    if temperaturas is None:
        temperaturas = [0.1, 0.5, 1.0]

    resultados = {}

    for temp in temperaturas:
        respostas = []

        for i in range(repeticoes):
            resultado = llm_client.chat(
                prompt=prompt,
                system_prompt=system_prompt,
                temperature=temp,
                max_tokens=400
            )

            respostas.append(
                resultado["resposta"]
            )

            time.sleep(1)

        consistencia = medir_consistencia(respostas)

        resultados[temp] = {
            "respostas": respostas,
            "consistencia": consistencia
        }

    return resultados


def avaliar_tokens(texto):
    return {
        "texto": texto,
        "tokens": contar_tokens(texto)
    }


def avaliar_acuracia(resposta, esperado):
    return {
        "resposta": resposta,
        "esperado": esperado,
        "acuracia": medir_acuracia(
            resposta,
            esperado
        )
    }


def avaliar_consistencia(respostas):
    return {
        "respostas": respostas,
        "consistencia_percentual": medir_consistencia(
            respostas
        )
    }


def avaliar_temperatura(
    llm_client,
    prompt,
    system_prompt=None
):
    return {
        "prompt": prompt,
        "resultados": testar_temperatura(
            llm_client,
            prompt,
            system_prompt
        )
    }


if __name__ == "__main__":
    relatorio = {}

    relatorio["tokens"] = avaliar_tokens(
        "Exemplo de texto simples"
    )

    relatorio["acuracia"] = avaliar_acuracia(
        "POSITIVO",
        "POSITIVO"
    )

    relatorio["acuracia_extracao"] = avaliar_acuracia(
        "nome: João, idade: 20",
        {
            "nome": "João",
            "idade": 20
        }
    )

    relatorio["acuracia_lista"] = avaliar_acuracia(
        "O código possui Injeção SQL, falta de tratamento de erros e não usa tipagem.",
        [
            "SQL Injection via f-string",
            "Sem type hints",
            "Ausência de tratamento de exceção"
        ]
    )

    relatorio["consistencia"] = avaliar_consistencia(
        ["Sim", "sim", "SIM"]
    )

    print(relatorio)