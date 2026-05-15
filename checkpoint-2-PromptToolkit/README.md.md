# 🧰 Prompt Toolkit — Checkpoint 02

**Disciplina:** Prompt Engineering and Artificial Intelligence  
**Instituição:** FIAP — Ciência da Computação 2026  
**Professor:** Jorge Luiz Gomes  
**Módulo:** 2 — Prompt Engineering Básico (Aulas 05 a 08)  
**Grupo:** GameOps Studio  
**Domínio:** Games — Operações e Suporte para Jogos Online Multiplayer

---

# 📋 Sobre o Projeto

O **Prompt Toolkit** é uma ferramenta desenvolvida em Python para aplicar automaticamente técnicas de Prompt Engineering em tarefas reais do domínio de games.

O sistema testa diferentes estratégias de prompting, compara os resultados e recomenda a abordagem mais eficiente para cada tipo de problema.

O projeto utiliza um modelo LLM executado localmente via Ollama.

---

# 🎮 Problema Resolvido

A empresa fictícia **GameOps Studio** recebe diariamente milhares de informações em texto relacionadas aos seus jogos online multiplayer, incluindo:

- reviews de jogadores;
- relatórios de bugs;
- comentários sobre atualizações;
- patch notes;
- trechos de código para revisão.

Analisar tudo isso manualmente demanda tempo e aumenta o risco de erros operacionais.

O toolkit resolve esse problema automatizando a avaliação das técnicas de prompting mais eficientes para cada tarefa.

---

# 🏗️ Arquitetura

```text
inputs.json
   ↓
prompt_builder
   ↓
techniques
(ZS / FS / CoT / Role)
   ↓
llm_client (Ollama)
   ↓
evaluator
   ↓
report
   ↓
output/
```

---

# 📁 Estrutura do Projeto

```text
prompt-toolkit/
├── main.py
├── requirements.txt
├── .env
├── data/
│   └── inputs.json
├── prompts/
│   ├── system_prompts.json
│   └── templates.json
├── src/
│   ├── llm_client.py
│   ├── prompt_builder.py
│   ├── techniques.py
│   ├── evaluator.py
│   └── report.py
├── output/
│   ├── resultados.csv
│   └── graficos/
└── README.md
```

---

# ⚙️ Stack Técnica

| Tecnologia | Uso |
|---|---|
| Python 3.11+ | Linguagem principal |
| Ollama | Execução local do LLM |
| llama3 | Modelo de linguagem |
| requests | Comunicação HTTP |
| pandas | Manipulação de dados |
| matplotlib | Geração de gráficos |
| python-dotenv | Variáveis de ambiente |
| tiktoken | Contagem de tokens |

---

# 🚀 Como Executar

## 1. Instalar dependências

```bash
pip install -r requirements.txt
```

---

## 2. Instalar Ollama

Download oficial:

https://ollama.com/download

---

## 3. Baixar o modelo

```bash
ollama pull llama3.1
```

---

## 4. Iniciar servidor Ollama

```bash
ollama serve
```

---

## 5. Executar o projeto

```bash
python main.py
```

---

# 📊 Técnicas Implementadas

| Técnica | Descrição |
|---|---|
| Zero-Shot | Prompt sem exemplos |
| Few-Shot | Prompt com exemplos |
| Chain-of-Thought | Raciocínio passo a passo |
| Role Prompting | Persona especialista |

---

# 📋 Tarefas do Domínio

| Tarefa | Objetivo |
|---|---|
| Classificação de Sentimento | Classificar reviews |
| Extração de Entidades | Extrair dados de bug reports |
| Sumarização | Resumir patch notes |
| Code Review | Identificar problemas em código |

---

# 📈 Resultados Obtidos

## 🎮 Classificação de Sentimento

O sistema classificou reviews como:

- POSITIVO;
- NEGATIVO;
- MISTO.

### Exemplo

```text
"Jogo incrível! Melhor lançamento do ano."
→ POSITIVO
```

---

## 🐞 Extração de Entidades

O toolkit extrai automaticamente:

- jogador;
- mapa;
- habilidade;
- tipo de bug;
- data.

### Exemplo

```json
{
  "jogador": "Ana Lima",
  "mapa": "Floresta Sombria",
  "habilidade": "Trovão",
  "tipo_bug": "crash",
  "data": "05/05/2025"
}
```

---

## 📝 Sumarização

Patch notes extensos foram resumidos em:

- bullet points;
- linguagem executiva;
- foco nas mudanças críticas.

---

## 💻 Code Review

O sistema identificou automaticamente:

- SQL Injection;
- ausência de tratamento de exceções;
- problemas com `None`;
- falta de type hints.

---

# 📉 Avaliação

O sistema mede automaticamente:

- acurácia;
- consistência;
- quantidade de tokens;
- tempo de resposta.

Os resultados são exportados em CSV e gráficos.

---

# 🏆 Melhor Técnica

A técnica com melhor desempenho geral foi:

## ✅ Role Prompting + Chain-of-Thought

### Motivos

- maior precisão;
- melhor raciocínio;
- respostas mais completas;
- melhor detecção de bugs complexos.

---

# 📌 Guia de Bolso

| Técnica | Melhor uso |
|---|---|
| Zero-Shot | Resumos rápidos |
| Few-Shot | Reviews e classificação |
| Few-Shot + JSON | Extração estruturada |
| Chain-of-Thought | Debug complexo |
| Role Prompting | Revisão especializada |

---

# 💡 Reflexão

## O que surpreendeu?

Pequenas mudanças nos prompts impactaram significativamente os resultados.

Prompts mais estruturados produziram respostas mais confiáveis.

---

## O que faríamos diferente?

Em futuras versões:

- testar novos modelos;
- ampliar datasets;
- incluir métricas mais avançadas;
- adicionar benchmark automático.

---

# ✅ Conclusão

O Prompt Toolkit demonstrou que diferentes tarefas exigem diferentes técnicas de prompting.

Não existe uma técnica universalmente melhor.

No domínio de games, o toolkit pode reduzir tempo operacional, melhorar suporte técnico e aumentar a qualidade da manutenção dos jogos.

---

# 📚 Referências

- FIAP — Prompt Engineering Básico
- Ollama Documentation
- Prompt Engineering Guide
- Brown et al. — *Language Models are Few-Shot Learners*
- Wei et al. — *Chain-of-Thought Prompting*
