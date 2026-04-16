import requests
# base_url = "https://pokeapi.co/api/v2/"
#
# def get_pokemon_info(name):
#     url = f"{base_url}/pokemon/{name}"
#     response = requests.get(url)
#
#     if response.status_code == 200:
#         pokemon_data = response.json()
#         return pokemon_data
#     else:
#         print(f"Failed to retrieve data {response.status_code}")
#         return None
#
#
# pokemon_name = "pikachu"
# pokemon_info = get_pokemon_info(pokemon_name)
# if pokemon_info:
#     print(f"Pokemon's name is: {pokemon_info['name']}")
#     print(f"Pokemon's ID is: {pokemon_info['id']}")
# github_url = "https://api.github.com"
# def get_github_activity(name):
#     url = f"{github_url}/users/{name}/events"
#     response = requests.get(url)
#     if response.status_code == 200:
#         github_data = response.json()
#         return github_data
#     else:
#         print(f"You had an error! {response.status_code}")
#         return 0
# gh_data = get_github_activity("DarthLamb")
# print(gh_data)





def get_git_data(user):
    user_data = requests.get(f"https://api.github.com/users/{user}/events")
    return user_data

git_data = get_git_data(input("Please enter your git-Username: "))
event = git_data.json()


print(event)


if git_data.status_code == 200:
    for item in event:
        if item['type'] == 'CreateEvent':
            print(f"created {item['payload']['ref_type']} {item['payload']['ref']}")










































