# () -> parentheses
# [] -> square brackets
# {} -> curly braces

# Tuples are immutable

masala_spaces = ("cardamom", "cinnamon", "cloves")

(spice1, spice2, spice3) = masala_spaces
print(f"masala spices:{spice1}, {spice2}, {spice3}")

a,b = 2, 5
print(f"ratio of a:{a} and ration of b:{b}")

# swapping of two numbers
a, b = b, a
print(f"ratio of a:{a} and ration of b:{b}")

# membership testing
print(f"Is cloves in masala spices? {'cloves' in masala_spaces}")