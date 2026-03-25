# Sistema de Telemetria e Verificação de Decolagem

Este projeto foi desenvolvido como parte de um trabalho acadêmico para simular e analisar a telemetria de um veículo espacial durante a fase de decolagem. O sistema utiliza algoritmos de verificação, análises energéticas e assistência por IA para garantir a segurança e eficiência da missão.

## Conteúdo do Repositório

*   `trabalho_telemetria.ipynb`: Notebook Jupyter contendo o código Python, a simulação dos dados e a lógica do algoritmo de verificação.
*   `trabalho_telemetria.py`: Script Python puro com a implementação das funções principais.
*   `relatorio_academico.pdf`: Relatório completo detalhando todas as fases do projeto.

## Funcionalidades

1.  **Simulação de Telemetria:** Geração de dados aleatórios dentro de faixas realistas para temperatura, integridade, energia e pressão.
2.  **Algoritmo de Decisão:** Lógica robusta para determinar se a decolagem deve prosseguir ou ser abortada.
3.  **Análise Energética:** Cálculo de autonomia considerando capacidade, carga atual, consumo e perdas.
4.  **Integração com IA:** Classificação de dados e identificação de anomalias utilizando modelos avançados de linguagem.

## Como Executar o Código

### Pré-requisitos

*   Python 3.x
*   Bibliotecas: `json`, `random` (padrão do Python)
*   Para o notebook: `jupyter` ou `nbformat`

### Instruções

1.  Clone este repositório:
    ```bash
    git clone <link-do-repositorio>
    ```
2.  Navegue até o diretório do projeto:
    ```bash
    cd <nome-do-diretorio>
    ```
3.  Execute o script Python:
    ```bash
    python trabalho_telemetria.py
    ```
4.  Ou abra o notebook `trabalho_telemetria.ipynb` em seu ambiente Jupyter favorito.

## Prints da Execução

### Saída do Console:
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
```

---
**Autor:** Marcos Benevenuto
**Data:** 24 de Março de 2026
