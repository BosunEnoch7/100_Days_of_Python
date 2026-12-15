# Day 9: Dictionaries and Nesting

# PART 1: Dictionary basics
# A dictionary stores data as key: value pairs.

programming_dictionary = {
    "Bug": "An error in a program that prevents it from running as expected.",
    "Function": "A piece of code that you can easily call over and over again.",
}

# Get a value using its key
print(programming_dictionary["Bug"])

# Add a new item
programming_dictionary["Loop"] = "The action of doing something over and over again."

# Edit an existing item
programming_dictionary["Bug"] = "A moth in your computer."

# Loop through a dictionary (this loops through the KEYS)
for key in programming_dictionary:
    print(key)
    print(programming_dictionary[key])

# Delete an item
del programming_dictionary["Loop"]

# Empty a whole dictionary
# programming_dictionary = {}



# PART 3: Nesting
# You can put lists and dictionaries inside other dictionaries or lists.

# a) A list inside a dictionary
travel_by_country = {
    "France": ["Paris", "Lille", "Dijon"],
    "Germany": ["Berlin", "Hamburg", "Stuttgart"],
}
print(travel_by_country["France"][1])        # Lille

# b) A dictionary inside a dictionary (like a server config)
servers = {
    "web-01": {"status": "running", "ports": [80, 443]},
    "db-01": {"status": "stopped", "ports": [5432]},
}
print(servers["web-01"]["status"])           # running
print(servers["web-01"]["ports"][1])         # 443

# c) A dictionary inside a list
travel_log = [
    {
        "country": "France",
        "visits": 12,
        "cities": ["Paris", "Lille", "Dijon"],
    },
    {
        "country": "Germany",
        "visits": 5,
        "cities": ["Berlin", "Hamburg", "Stuttgart"],
    },
]
print(travel_log[0]["cities"][2])            # Dijon


# PART 4: Add to the nested travel log (exercise)
# This function adds a new country dictionary to the travel_log list.

def add_new_country(country_visited, times_visited, cities_visited):
    new_country = {
        "country": country_visited,
        "visits": times_visited,
        "cities": cities_visited,
    }
    travel_log.append(new_country)


add_new_country("Russia", 2, ["Moscow", "Saint Petersburg"])
print(travel_log)