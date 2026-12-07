# Boolean

is_boiling = True
count = 5

total_actions = is_boiling + count
print(f"Total count: {total_actions}")

ginger_present = 0 # no ginger
print(f"Is there ginger present in masala tea? {bool(ginger_present)}")

# and -> tea and cookies, both should be true
# or -> tea or coffee, any one can true

water_hot = True
tea_added = False

can_serve = water_hot and tea_added
print(f"Can serve chai? {can_serve}")


