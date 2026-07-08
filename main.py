import requests
import pprint



api_key = "COLOQUE_SUA_CHAVE_AQUI"

link_api = "http://api.weatherapi.com/v1/current.json"

parametros = {
    "key": api_key,
    "q": "Sao Paulo",
    "lang": "pt"
}

resposta = requests.get(link_api, params=parametros)


if resposta.status_code == 200:
    dados_requisicao = resposta.json()
    temp = dados_requisicao["current"]["temp_c"]
    descricao = dados_requisicao["current"]["condition"]["text"]
    localizacao = dados_requisicao["location"]["localtime"]
    print(f"O dia e horario são: {localizacao}")
    print(f"A temperatura atual em São Paulo é de {temp}°C")
    print(f"A condição do tempo é: {descricao}")