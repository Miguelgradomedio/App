import  requests

url = "http://localhost:5678/webhook-test/d627c700-a8ff-4d8f-aa88-b0384e9af739/Ia/:algo"

try:

    r = requests.get(url, timeout=30)
    print(r.json())

    for pregunta in r.json()["preguntas"]:
        print(pregunta)
except requests.exceptions.Timeout as e:
    print(e)
except requests.exceptions.ConnectionError as e:
    print(e)


