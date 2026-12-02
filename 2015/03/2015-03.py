import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../..')))

from mylib.input import input

file = os.path.dirname(__file__)+"/input.txt"

def first():
    moves = input(file)

    houses = set()
    location = (0, 0)
    houses.add(location)

    for m in moves[0]:
        if m == '^':
            location = (location[0], location[1]+1)
        elif m == 'v':
            location = (location[0], location[1]-1)
        elif m == '>':
            location = (location[0]+1, location[1])
        elif m == '<':
            location = (location[0]-1, location[1])
        
        houses.add(location)

    print("Houses visited:", len(houses))

def second():
    moves = input(file)

    houses = set()
    location_santa = (0, 0)
    location_robot = (0, 0)
    houses.add(location_santa)

    for i, m in enumerate(moves[0]):
        if i % 2 == 0:
            if m == '^':
                location_santa = (location_santa[0], location_santa[1]+1)
            elif m == 'v':
                location_santa = (location_santa[0], location_santa[1]-1)
            elif m == '>':
                location_santa = (location_santa[0]+1, location_santa[1])
            elif m == '<':
                location_santa = (location_santa[0]-1, location_santa[1])
            
            houses.add(location_santa)
        else:
            if m == '^':
                location_robot = (location_robot[0], location_robot[1]+1)
            elif m == 'v':
                location_robot = (location_robot[0], location_robot[1]-1)
            elif m == '>':
                location_robot = (location_robot[0]+1, location_robot[1])
            elif m == '<':
                location_robot = (location_robot[0]-1, location_robot[1])
            
            houses.add(location_robot)
    
    print("Houses visited:", len(houses))

first()
second()