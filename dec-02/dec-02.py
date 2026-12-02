
"""
Part 1 - Recipe
1. Work out a way to calculate distance between two chars.
2. Work out how to increment a calculator. 
3. Handle wrapping around.
"""

# Test data
data = "obbvb"


# Actual data
data_file = open("dec-02/puzzle-input.txt", "r")
data = data_file.read()
data_file.close()


"""Solution"""
waypoints_pattern = "roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv"

def get_distance(start, end):
    
    distances_red = {
        'o': 1,
        'y': 2,
        'g': 3,
        'b': 4,
        'v': 5,
        'r': 6,
    }
    distances_orange = {
        'o': 6,
        'y': 1,
        'g': 2,
        'b': 3,
        'v': 4,
        'r': 5,
    }
    distances_yellow = {
        'o': 5,
        'y': 6,
        'g': 1,
        'b': 2,
        'v': 3,
        'r': 4,
    }
    distances_green = {
        'o': 4,
        'y': 5,
        'g': 6,
        'b': 1,
        'v': 2,
        'r': 3,
    }
    distances_blue = {
        'o': 3,
        'y': 4,
        'g': 5,
        'b': 6,
        'v': 1,
        'r': 2,
    }
    distances_violet = {
        'o': 2,
        'y': 3,
        'g': 4,
        'b': 5,
        'v': 6,
        'r': 1,
    }

    if start == 'r':
        return distances_red[end]
    
    elif start == 'o':
            return distances_orange[end]
   
    elif start == 'y':
            return distances_yellow[end]
    
    elif start == 'g':
            return distances_green[end]
    
    elif start == 'b':
            return distances_blue[end]
    
    else:
            return distances_violet[end]

#print(get_distance('v','r'))

distances = []

for position, waypoint in enumerate(data):

    # Logic for the first move
    if position == 0:
        first_moves = {
                'r': 0,
                'o': 1,
                'y': 2,
                'g': 3,
                'b': 4,
                'v': 5,
            }
        distances.append(first_moves[waypoint])
        
    # Logic for the final move
    if position == len(data) - 1:
        break

    # Logic for all other moves

    else:
        start = data[position]
        end = data[position + 1]
        distances.append(get_distance(start, end))


print(f"{distances=}")

part_1_answer = sum(distances)
print(f"{part_1_answer=}")