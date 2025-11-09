import requests
import json
import time

# URL do servidor
url = "http://localhost:50027/api/recommend"

# Cabeçalhos e corpo da requisição (equivalente ao --header e --post-data do wget)
headers = {
    "Content-Type": "application/json"
}

data = {
    "songs": ["Yesterday", "Bohemian Rhapsody"]
}

# Intervalo entre as requisições (em segundos)
interval = 10

print(f"Iniciando requisições regulares para {url} a cada {interval} segundos...\n")

while True:
    try:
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
