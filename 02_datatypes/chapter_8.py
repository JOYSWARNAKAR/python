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