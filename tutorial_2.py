import requests

baseurl = 'https://rickandmortyapi.com/api/'
endpoint = 'character'
r = requests.get(baseurl + endpoint)

data = r.json()
pages = data['info']['pages']
print(data['results'][0])