import requests
import json
import time
# import pandas as pd
import csv
import random


# Caminho para o arquivo
arquivo = "/home/datasets/spotify/2023_spotify_songs.csv"

# Lista para armazenar as m�sicas
musicas = []

# Abrir o arquivo e ler linha por linha
with open(arquivo, "r", encoding="utf-8") as f:
    leitor = csv.reader(f, delimiter=",") 
    next(leitor)  # pula o cabe�alho ("artist_name", "track_name")

    for linha in leitor:
        if len(linha) >= 2:  # evita linhas vazias ou incompletas
            artista, faixa = linha[0].strip(), linha[1].strip()
            musicas.append(faixa)

# URL do servidor
url = "http://10.42.0.101:50027/api/recommend"

# Cabeçalhos e corpo da requisição (equivalente ao --header e --post-data do wget)
headers = {
    "Content-Type": "application/json"
}


# Intervalo entre as requisições (em segundos)
interval = 10

print(f"Iniciando requisições regulares para {url} a cada {interval} segundos...\n")

while True:
    try:
        # Quantidade de Musicas
        n = random.randint(1, 5)

        # Escolher 5 músicas aleatórias
        amostra = random.sample(musicas, n)

        data = {
            "songs": amostra
        }
        print(data)
        response = requests.post(url, headers=headers, data=json.dumps(data))

        
        # Exibir informações similares ao --server-response do wget
        print("=" * 60)
        print("Status:", response.status_code)
        print("Headers de resposta:")
        for key, value in response.headers.items():
            print(f"  {key}: {value}")
        print("Corpo da resposta:")
        print(response.text)
        print("=" * 60)

    except requests.exceptions.RequestException as e:
        print("Erro ao fazer requisição:", e)

    # Espera antes da próxima requisição
    time.sleep(interval)
