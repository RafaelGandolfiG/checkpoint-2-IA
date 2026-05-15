import requests
import time
import os
from dotenv import load_dotenv

load_dotenv()


class LLMClient:
    def __init__(self):
        self.host = os.getenv("OLLAMA_HOST", "http://localhost:11434")
        self.model = os.getenv("OLLAMA_MODEL", "llama3")
        self.endpoint = self.host + "/api/chat"

    def chat(self, prompt, system_prompt=None, temperature=0.7, max_tokens=500):
        messages = []

        # system prompt padronizado com o evaluator
        if system_prompt is not None:
            messages.append({
                "role": "system",
                "content": system_prompt
            })

        messages.append({
            "role": "user",
            "content": prompt
        })

        payload = {
            "model": self.model,
            "messages": messages,
            "stream": False,
            "options": {
                "temperature": temperature,
                "num_predict": max_tokens
            }
        }

        inicio = time.time()

        for tentativa in range(3):
            try:
                resposta = requests.post(
                    self.endpoint,
                    json=payload,
                    timeout=120
                )

                if resposta.status_code != 200:
                    print("Erro do servidor:", resposta.text)
                    resposta.raise_for_status()

                dados = resposta.json()

                tempo_ms = round((time.time() - inicio) * 1000)

                return {
                    "resposta": dados["message"]["content"],
                    "tokens_prompt": dados.get("prompt_eval_count", 0),
                    "tokens_resposta": dados.get("eval_count", 0),
                    "tempo_ms": tempo_ms
                }

            except requests.exceptions.Timeout:
                print("Timeout. Tentando novamente...")
                time.sleep(2)

            except requests.exceptions.ConnectionError:
                print("Erro de conexão. Tentando novamente...")
                time.sleep(2)

            except Exception as erro:
                print("Erro:", erro)
                break

        return {
            "resposta": "Erro ao conectar com Ollama",
            "tokens_prompt": 0,
            "tokens_resposta": 0,
            "tempo_ms": 0
        }