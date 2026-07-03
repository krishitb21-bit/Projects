import requests

base_url = 'https://pokeapi.co/api/v2/'

def get_pokeinfo(name):
    url = f'{base_url}pokemon/{name}'
    response = requests.get(url)
    if response.status_code == 200:
        pokemon_data = response.json()
        return pokemon_data
    else:
        print(f'ERROR: {response.status_code}')

pokemon1 = input('Pokemon Name: ').lower()
pokemon_db = get_pokeinfo(pokemon1)

if pokemon_db:
    print(f'Name: {pokemon_db['name']}')
    print(f'height : {pokemon_db['height']}')
    print(f'weight : {pokemon_db['weight']}')
    print('abilities')
    for i in pokemon_db["abilities"]:
        ability = i['ability']['name']
        print(f"----{ability}")


