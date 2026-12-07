spice_mix = set() #set is a data type,which represents a collection of things

print(f"Initial spice mix id:{id(spice_mix)}")
print(f"Initial spice mix id:{spice_mix}")


spice_mix.add("Ginger")
spice_mix.add("cardamom")
spice_mix.add("lemon")

print(f"Initial spice mix id:{spice_mix}")
print(f"After spice mix id:{id(spice_mix)}")

# mutable -> changable, Eg: Lists, Dictionaries, Sets, etc
# immutable -> not changable, Eg: Strings, Tuples, Numbers, etc

# Sets are mutable, which means we can change the contents of a set after it has been created, But memory reference(location) remains the same. In this example, we start with an empty set called `spice_mix`, and then we add three items to it: "Ginger", "cardamom", and "lemon".
