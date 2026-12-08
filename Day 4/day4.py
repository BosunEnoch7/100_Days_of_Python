#printing random names of my friends from the list

import random

My_friends = ["Jane", "Joy", "Samuel", "Godwin", "Emmanuel", "Glory", "Paul", "Esther"]

#Option_1
print(random.choice(My_friends)) 

#Option_2
Random_names = random.randint(0, 8)
print(My_friends[Random_names])