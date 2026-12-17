# Advent of Code 2026 - Day 2
# Input is a long string of repeated characters.
# start by importing the input file, then iterate through each character in the string.
# Count the total number of all characters in the string.
# Initialize a counter for the total number of characters.
total_characters = 0
# Start = "r"
testString = "rvgovgoggy" # = 43?
standardorder = {"r": 1, "o": 2, "y": 3, "g": 4, "b": 5, "v": 6}

# imports the data from file and has a count of 938 operations from starting character "r"
with open("puzzleinput.txt", "r") as f:
    for string in f:
        chars = list(string)
        total_characters += len(chars)
print("Total characters: ", total_characters)

nxt = standardorder["r"]
current = standardorder["r"]
print(standardorder[nxt] - standardorder[current])

'''for waypoint in chars:
    currentPlace = waypoint[0]
    nextPlace = waypoint[]
    count = standardorder[nextPlace] - standardorder[currentPlace]
    totalDistance += count
print(totalDistance)'''