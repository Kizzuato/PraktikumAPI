import requests
# url = "https://api.github.com/users/octocat"
# respons = requests.get(url, timeout=10)
# print(respons.status_code)
# data = respons.json()
# print(data["login"])

def ambil_user():
    url = "https://api.github.com/users/Kkkkkkkkkkkkkkkkkkkk"
    respons = requests.get(url, timeout=10)
    if respons.status_code == 200:
        return respons.json()
    return None

ambil_user()