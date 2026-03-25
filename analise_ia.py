from openai import OpenAI
import json

client = OpenAI()

def realizar_analise_ia(dados_telemetria):
    prompt = f"""
    Como um especialista em engenharia aeroespacial e análise de dados, realize uma análise assistida por IA dos seguintes dados de telemetria de decolagem:
    
    Dados: {json.dumps(dados_telemetria, indent=2)}
    
    Sua análise deve conter:
    1. Classificação dos dados (quais são nominais, críticos, etc).
    2. Identificação de possíveis anomalias (mesmo que sutis ou tendências).
    3. Sugestões de risco e ações preventivas.
    
    Responda em Português Brasileiro, de forma profissional e detalhada, adequada para um trabalho acadêmico.
    """
    
    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[{"role": "user", "content": prompt}]
    )
    return response.choices[0].message.content

# Dados de exemplo (os mesmos da execução anterior para consistência)
dados = {
  "temperatura_interna": 22.57,
  "temperatura_externa": 81.68,
  "integridade_estrutural": 1,
  "niveis_energia_percent": 98.5,
  "pressao_tanques_psi": 4500,
  "status_modulos_criticos": {
    "propulsao": "OK",
    "navegacao": "OK",
    "comunicacao": "OK",
    "suporte_vida": "OK"
  }
}

analise = realizar_analise_ia(dados)
with open("analise_ia_resultado.md", "w") as f:
    f.write(analise)
print("Análise por IA gerada com sucesso.")
