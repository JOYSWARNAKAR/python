# Dictionary

chai_order = dict(type="Masala Tea", size="Large", sugar=2)

print(f"Chai order: {chai_order}")
#Chai order: {'type': 'Masala Tea', 'size': 'Large', 'sugar': 2}

chai_recipe = {}

chai_recipe["base"] = "black tea"
chai_recipe["liquid"] = "milk"

print(f"Recipe base: {chai_recipe['base']}")

print(f"Recipe : {chai_recipe}")
# Recipe : {'base': 'black tea', 'liquid': 'milk'}

del chai_recipe["liquid"]
print(f"Recipe : {chai_recipe}")
# Recipe : {'base': 'black tea'} 

print(f"Is sugar in the order? {'sugar' in chai_order}")

chai_order = {"type": "Ginger Tea", "size": "Small", "sugar": 1}

print(f"Order details(keys): {chai_order.keys()}")
print(f"Order details(values): {chai_order.values()}")
print(f"Order details(items): {chai_order.items()}")

# Order details(keys): dict_keys(['type', 'size', 'sugar'])
# Order details(values): dict_values(['Ginger Tea', 'Small', 1])
# Order details(items): dict_items([('type', 'Ginger Tea'), ('size', 'Small'), ('sugar', 1)])

anime = { "name": "Naruto", "episodes": 220, "genre": "Action" }
last_episode = anime.popitem()

print(f"Removed last episode: {last_episode}")  
#Removed last episode: ('genre', 'Action')

extra_info = {"rating": 8, "studio": "Pierrot", "country": "Japan"}
anime.update(extra_info)

print(f"Updated anime details: {anime}")
# Updated anime details: {'name': 'Naruto', 'episodes': 220, 'rating': 8, 'studio': 'Pierrot', 'country': 'Japan'}

amine_episodes = anime["episodes"]
print(f"Anime episodes are: {amine_episodes}")
# Anime episodes are: 220

fans_note = anime.get("name", "NO Note")
print(f"fans_note is: {fans_note} ")
# fans_note is: Naruto 

fans_note = anime.get("note", "NO Note")
print(f"fans_note is: {fans_note} ")
# fans_note is: NO Note