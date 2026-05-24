import random
from functools import reduce

prefixes = ['Mystic', 'Golden', 'Dark', 'Shadow', 'Silver']
suffixes = ['storm', 'song', 'fire', 'blade', 'whisper']

def capitalize_suffix(name):
  return name.capitalize()

capitalized_suffixes=list(map(capitalize_suffix,suffixes))

#[expression for item in dataset if condition]

random_names = [random.choice(prefixes) + random.choice(capitalized_suffixes) 
                for _ in range(10)]

#random_names=[random.choice(prefixes)+random.choice(capitalized_suffixes) 
# for suffix,prefix  in zip(prefixes,suffixes) ]

print(random_names)

def fire_in_name(name):
  return "Fire" in name

fire_in_name(name="Fire")

def concatenate_names(name1,name2):
  return name1+" "+name2

print(concatenate_names("Sanchita","Pathak"))

#Applying filter of fire_in_name to random_names

filtered_names=list(filter(fire_in_name,random_names))
print("Filtered names:",filtered_names)

reduced_names=reduce(concatenate_names,filtered_names)
print("Reduced names:",reduced_names)

def display_name_info():

  print("Follwing are the generated random names:")
  for name in random_names:
    print(name)


  print('Names that have "Fire" keyword:' )
  for name in filtered_names:
    print(name)

  print("Names that are reduced:\n",reduced_names)

display_name_info()


