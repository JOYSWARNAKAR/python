# set
essentials_tea = {"masala tea", "ginger tea", "lemon tea"}
optional_tea = {"green tea", "herbal tea", "masala tea"}

all_tea = essentials_tea | optional_tea
print(f"All spices: {all_tea}")

# All spices: {'masala tea', 'green tea', 'lemon tea', 'ginger tea', 'herbal tea'}
# Union -> |

common_tea = essentials_tea & optional_tea
print(f"Common tea: {common_tea}")

# Common tea: {'masala tea'}
# intersection -> &

only_in_essentials_tea = essentials_tea - optional_tea
print(f"Only in essentials_tea: {only_in_essentials_tea}")

# Only in essentials_tea: {'ginger tea', 'lemon tea'}

print(f"Is 'lemon tea' in essentials_tea? {'lemon tea' in essentials_tea} ")

# Is 'lemon tea' in essentials_tea? True 