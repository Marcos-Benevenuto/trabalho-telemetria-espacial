# Sistema de Telemetria e Verificação de Decolagem

Este projeto foi desenvolvido por **Marcos Benevenuto** como parte de um trabalho acadêmico para simular e analisar a telemetria de um veículo espacial durante a fase de decolagem. O sistema utiliza algoritmos de verificação, análises energéticas e assistência por IA para garantir a segurança e eficiência da missão.

## 🚀 Conteúdo do Repositório

*   `relatorio_academico.pdf`: Relatório completo detalhando todas as fases do projeto, incluindo análise energética e reflexão crítica.
*   `trabalho_telemetria.ipynb`: Notebook Jupyter contendo o código Python, a simulação dos dados e a lógica do algoritmo de verificação.
*   `trabalho_telemetria.py`: Script Python puro com a implementação das funções principais.
*   `analise_ia.py`: Script utilizado para gerar a análise assistida por inteligência artificial.

## 📊 Funcionalidades do Projeto

1.  **Simulação de Telemetria:** Geração de dados reais para temperatura (interna/externa), integridade estrutural, níveis de energia e pressão dos tanques.
2.  **Algoritmo de Decisão:** Lógica automatizada que decide entre "PRONTO PARA DECOLAR" ou "DECOLAGEM ABORTADA" com base em faixas seguras.
3.  **Análise Energética:** Cálculo detalhado de autonomia considerando capacidade (5000 kWh), consumo de decolagem e perdas de sistema.
4.  **Análise por IA:** Classificação detalhada dos dados e identificação de riscos preventivos.

## 💻 Como Executar o Código

### Pré-requisitos
*   Python 3.x instalado.
*   Bibliotecas padrão: `json`, `random`.

### Instruções
1.  Navegue até a pasta do projeto.
2.  Execute o script principal:
    ```bash
    python trabalho_telemetria.py
    ```

## 📸 Exemplo de Execução (Prints)

Ao executar o sistema, os resultados obtidos são:

```text
--- INICIANDO SISTEMA DE TELEMETRIA ---
Dados Recebidos: {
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

--- EXECUTANDO ALGORITMO DE VERIFICAÇÃO ---
Resultado: PRONTO PARA DECOLAR

--- ANÁLISE ENERGÉTICA ---
Capacidade Total: 5000 kWh
Energia Disponível: 4925.0 kWh
Perda Estimada (5%): 246.25 kWh
Saldo após Decolagem: 3878.75 kWh
Status: Suficiente
