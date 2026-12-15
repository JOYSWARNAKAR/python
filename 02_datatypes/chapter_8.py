# List is mutable

ingredients = ["flour", "sugar", "eggs", "milk"]
ingredients.append("butter")
print(f"Ingredients: {ingredients}")

ingredients.remove("sugar")
print(f"Ingredients: {ingredients}")

spices = ["cardamom", "cinnamon", "cloves"]
chai_ingredients = ["water", "milk", "tea leaves"]

chai_ingredients.extend(spices)
print(f"Chai : {chai_ingredients}")

print(chai_ingredients[0]) 

chai_ingredients.insert(2, "masala")
print(f"Chai : {chai_ingredients}")

last_added = chai_ingredients.pop()
print(last_added)
print(f"Chai : {chai_ingredients}")

chai_ingredients.reverse()
print(f"Chai : {chai_ingredients}")

chai_ingredients.sort()
print(f"Chai : {chai_ingredients}")

sugar_levels = [1,2,3,4,5]
print(f"Maximum sugar level: {max(sugar_levels)}")
print(f"Minimum sugar level: {min(sugar_levels)}")

# operator overloading

base_liquids = ["water", "milk"]
extra_flavour = ["ginger"]
chai_mixture = base_liquids + extra_flavour
print(f"Chai mixture: {chai_mixture}")

strong_brew = ["black tea"] * 3
print(f"Strong brew: {strong_brew}")

strong_brew = ["black tea", "water"] * 3
print(f"Strong brew: {strong_brew}")

#  bytearray -> In Python, a bytearray is a mutable sequence of integers in the range 0 <= x < 256.

order_tea = bytearray(b"MASALA TEA, LEMON TEA")
print(f"Order Tea: {order_tea}")  

# Order Tea: bytearray(b'MASALA TEA, LEMON TEA')
# bytearray() treats its arguments as source and encoding, not as two pieces of content. Its form is bytearray(string, encoding). 

raw_spice_data = bytearray(b"cardamon")
raw_spice_data= raw_spice_data.replace(b"card", b"cinn")
print(f"Raw spice data: {raw_spice_data}")

# Raw spice data: bytearray(b'cinnamon')