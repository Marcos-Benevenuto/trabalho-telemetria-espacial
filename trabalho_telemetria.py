import json
import random

# 1.1 Organização e descrição da telemetria
def gerar_dados_telemetria():
    """Simula a leitura de dados de telemetria."""
    dados = {
        "temperatura_interna": round(random.uniform(20.0, 35.0), 2),
        "temperatura_externa": round(random.uniform(-50.0, 150.0), 2),
        "integridade_estrutural": 1, # 1 para OK, 0 para falha
        "niveis_energia_percent": 98.5,
        "pressao_tanques_psi": 4500,
        "status_modulos_criticos": {
            "propulsao": "OK",
            "navegacao": "OK",
            "comunicacao": "OK",
            "suporte_vida": "OK"
        }
    }
    return dados

# 1.2 Algoritmo de verificação (Lógica)
# Faixas seguras predefinidas:
# Temp Interna: 15-40°C
# Temp Externa: -100 a 200°C
# Integridade: 1
# Energia: > 90%
# Pressão: 4000-5000 psi
# Módulos: Todos "OK"

def verificar_decolagem(dados):
    alertas = []
    
    if not (15 <= dados["temperatura_interna"] <= 40):
        alertas.append("Temperatura interna fora da faixa segura.")
    
    if not (-100 <= dados["temperatura_externa"] <= 200):
        alertas.append("Temperatura externa fora da faixa segura.")
        
    if dados["integridade_estrutural"] != 1:
        alertas.append("Falha na integridade estrutural detectada.")
        
    if dados["niveis_energia_percent"] < 90:
        alertas.append("Nível de energia insuficiente.")
        
    if not (4000 <= dados["pressao_tanques_psi"] <= 5000):
        alertas.append("Pressão dos tanques fora da faixa nominal.")
        
    for modulo, status in dados["status_modulos_criticos"].items():
        if status != "OK":
            alertas.append(f"Falha no módulo crítico: {modulo}")
            
    if not alertas:
        return True, "PRONTO PARA DECOLAR"
    else:
        return False, f"DECOLAGEM ABORTADA - Motivos: {', '.join(alertas)}"

# 1.4 Análise energética
def calcular_autonomia(capacidade_total_kwh, carga_atual_percent, consumo_decolagem_kwh, perda_percent):
    energia_disponivel = capacidade_total_kwh * (carga_atual_percent / 100)
    perda_estimada = energia_disponivel * (perda_percent / 100)
    energia_liquida = energia_disponivel - perda_estimada
    
    autonomia_restante = energia_liquida - consumo_decolagem_kwh
    
    return {
        "energia_disponivel_total": round(energia_disponivel, 2),
        "perda_estimada": round(perda_estimada, 2),
        "energia_apos_decolagem": round(autonomia_restante, 2),
        "status_energy": "Suficiente" if autonomia_restante > 0 else "Crítico"
    }

# Simulação da execução
if __name__ == "__main__":
    print("--- INICIANDO SISTEMA DE TELEMETRIA ---")
    telemetria = gerar_dados_telemetria()
    print(f"Dados Recebidos: {json.dumps(telemetria, indent=2)}")
    
    print("\n--- EXECUTANDO ALGORITMO DE VERIFICAÇÃO ---")
    pronto, mensagem = verificar_decolagem(telemetria)
    print(f"Resultado: {mensagem}")
    
    print("\n--- ANÁLISE ENERGÉTICA ---")
    # Exemplo: 5000 kWh total, 98.5% carga, 800 kWh decolagem, 5% perdas
    analise_e = calcular_autonomia(5000, telemetria["niveis_energia_percent"], 800, 5)
    print(f"Capacidade Total: 5000 kWh")
    print(f"Energia Disponível: {analise_e['energia_disponivel_total']} kWh")
    print(f"Perda Estimada (5%): {analise_e['perda_estimada']} kWh")
    print(f"Saldo após Decolagem: {analise_e['energia_apos_decolagem']} kWh")
    print(f"Status: {analise_e['status_energy']}")
