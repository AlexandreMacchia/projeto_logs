import psutil
import datetime

# Função para verificar o uso do disco
def verificar_uso_disco(limite_percentual):
    uso = psutil.disk_usage('/')
    percentual_usado = uso.percent
    return percentual_usado

# Função para registrar log
def registrar_log(mensagem):
    data_hora = datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    linha = f"[INFO] {data_hora} - {mensagem}\n"
    with open("projeto_logs.txt", "a") as arquivo:
        arquivo.write(linha)

# Execução principal
limite = 80  # Limite de uso do disco em %
uso_atual = verificar_uso_disco(limite)

if uso_atual > limite:
    registrar_log(f"ALERTA: Uso de disco em {uso_atual}% - acima do limite de {limite}%")
else:
    registrar_log(f"Uso de disco em {uso_atual}% - dentro do limite")