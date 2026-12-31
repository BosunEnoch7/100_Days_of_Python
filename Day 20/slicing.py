# Day 21: Slicing lists and tuples
# Format: [start : stop : step]. The stop position is NOT included.
piano_keys = ["a", "b", "c", "d", "e", "f", "g"]

print(piano_keys[2:5])      # ['c', 'd', 'e']   from position 2 up to (not including) 5
print(piano_keys[2:])       # ['c', 'd', 'e', 'f', 'g']   from position 2 to the end
print(piano_keys[:5])       # ['a', 'b', 'c', 'd', 'e']   from the start up to 5
print(piano_keys[2:5:2])    # ['c', 'e']        every 2nd item
print(piano_keys[::2])      # ['a', 'c', 'e', 'g']        every 2nd item of the whole list
print(piano_keys[::-1])     # ['g', 'f', 'e', 'd', 'c', 'b', 'a']   reversed

# Tuples slice the same way.
piano_tuple = ("do", "re", "mi", "fa", "so", "la", "ti")
print(piano_tuple[2:5])     # ('mi', 'fa', 'so')

# This is exactly how the snake skips its head when checking for tail collisions:
#   for segment in snake.segments[1:]: