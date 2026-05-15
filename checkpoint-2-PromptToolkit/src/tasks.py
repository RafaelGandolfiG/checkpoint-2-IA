DOMINIO = "Games — GameOps Studio"
EMPRESA = "GameOps Studio"
DESCRICAO = (
    "A GameOps Studio desenvolve e opera jogos online, recebendo "
    "reviews, bug reports, patch notes e codigo interno diariamente. "
    "O Prompt Toolkit ajuda a testar tecnicas de prompting para "
    "tarefas de NLP aplicadas ao ecossistema de games."
)

TAREFAS = [
    {
        "nome": "classificacao_sentimento",
        "tipo": "classificacao",
        "dominio": DOMINIO,
        "instrucao": (
            "Classifique a review do jogo como "
            "POSITIVO, NEGATIVO, NEUTRO ou MISTO."
        ),
        "formato_output": "Responda APENAS com a classificacao.",
        "exemplos_fewshot": [
            {"input": "Adorei o jogo, muito divertido.", "output": "POSITIVO"},
            {"input": "Pessimo, trava toda hora.", "output": "NEGATIVO"},
            {"input": "Bom jogo, mas servidores ruins.", "output": "MISTO"}
        ],
        "passos_cot": [
            "Identifique aspectos positivos",
            "Identifique aspectos negativos",
            "Compare ambos",
            "Defina a classificacao final"
        ],
        "persona": "professor_ia"
    },

    {
        "nome": "extracao_entidades",
        "tipo": "extracao",
        "dominio": DOMINIO,
        "instrucao": (
            "Extraia jogador, mapa, habilidade, tipo de bug e data "
            "de um bug report."
        ),
        "formato_output": (
            'Responda APENAS em JSON: '
            '{"jogador":"","mapa":"","habilidade":"","tipo_bug":"","data":""}'
        ),
        "exemplos_fewshot": [
            {
                "input": "Ana Lima reportou crash no mapa Floresta Sombria usando Trovao em 05/05/2025.",
                "output": '{"jogador":"Ana Lima","mapa":"Floresta Sombria","habilidade":"Trovao","tipo_bug":"crash","data":"05/05/2025"}'
            }
        ],
        "passos_cot": [
            "Identifique o nome do jogador",
            "Identifique o mapa",
            "Identifique a habilidade usada",
            "Identifique o tipo de bug",
            "Extraia a data",
            "Monte o JSON final"
        ],
        "persona": "cientista_dados"
    },

    {
        "nome": "sumarizacao_patch_notes",
        "tipo": "sumarizacao",
        "dominio": DOMINIO,
        "instrucao": "Resuma patch notes para um diretor de produto.",
        "formato_output": (
            "Resumo em bullet points destacando correcoes, "
            "performance e balanceamento."
        ),
        "exemplos_fewshot": [
            {
                "input": "Corrigido crash no mapa X e reduzido loading em 40%.",
                "output": "- Corrigido crash critico\n- Loading reduzido em 40%"
            }
        ],
        "passos_cot": [
            "Leia todas as alteracoes",
            "Identifique bugs corrigidos",
            "Identifique melhorias de performance",
            "Identifique mudancas de balanceamento",
            "Gere resumo executivo"
        ],
        "persona": "consultor_negocios"
    },

    {
        "nome": "code_review",
        "tipo": "code",
        "dominio": DOMINIO,
        "instrucao": (
            "Analise o codigo e identifique bugs, vulnerabilidades "
            "e melhorias."
        ),
        "formato_output": (
            "Liste problemas encontrados e sugestoes de correcao."
        ),
        "exemplos_fewshot": [
            {
                "input": "query = f'SELECT * FROM users WHERE id = {id}'",
                "output": "SQL Injection via f-string"
            }
        ],
        "passos_cot": [
            "Leia o codigo",
            "Busque vulnerabilidades",
            "Busque bugs logicos",
            "Sugira melhorias"
        ],
        "persona": "engenheiro_software"
    }
]