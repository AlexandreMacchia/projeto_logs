# analisador.py

def analisar_logs(caminho_arquivo):
    with open(caminho_arquivo, 'r') as arquivo:
        linhas = arquivo.readlines()

    alertas = []
    for linha in linhas:
        if "ERROR" in linha or "CRITICAL" in linha or "WARNING" in linha:
            alertas.append(linha.strip())

    return alertas

if __name__ == "__main__":
    caminho = "logs.txt"
    resultados = analisar_logs(caminho)

    print("🚨 Alertas encontrados:")
    for alerta in resultados:
        print(alerta)

    with open("alertas.txt", "w") as saida:
        for alerta in resultados:
            saida.write(alerta + "\n")