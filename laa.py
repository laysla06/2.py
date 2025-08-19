import requests
try: 
    url ="https://www.gucci.com/"
    resposta = requests.get(url)
    print(resposta.status_code)
    if status == 200:
        print("site encontrado! status:,status")
    else:
        print("site nao encontrado! staTUS;",status)
except:
    print("link nao existe ")