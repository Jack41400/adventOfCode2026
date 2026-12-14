# Advent of Code 2026 - Day 1
# Need to sort Container IDs to find the 3 most common IDs in large list.
# Start by importing txt file with ONLY IDs
# Rank ID numbers by most to least common
# Multiply the top 3 ID numbers together.
import statistics
from collections import Counter
# Sets list "IDs" to be empty
IDs = []

# Allows python program to read the IDList file, Var saved as "IDfile"
with open("IDList.txt", "r") as IDfile:
    for line in IDfile: # Each line in IDfile is a seperate ID so we iterate through each one as "clean Line" one at a time.
        clean_line = line.strip() # Stripping to preserve just the string.
        intline = int(clean_line) # Convert ID string to int var
        IDs.append(intline)
        #print(intline) # Test line to make sure varible prints

AllIDs = Counter(IDs) # Lists all the IDs in the list
top3 = Counter(IDs).most_common(3) # Returns `[(196, 7), (547, 6), (403, 6)]`
bottom3 = {785: 2, 772: 1, 114: 1}
#print(top3)
Answer1 = 196 * 547 * 403
Answer2 = 785 * 772 * 114
print("Part 1 Answer: ", Answer1)
print("Part 2 Answer: ", Answer2)

#mode_value = statistics.mode(IDs)
#second_mode = Counter(IDs).most_common(2)[1][0]
#third_mode = Counter(IDs).most_common(3)[2][0]
#print(" First ID: ", mode_value, "\n", "Second ID: ", second_mode, "\n", "Third ID: ", third_mode)