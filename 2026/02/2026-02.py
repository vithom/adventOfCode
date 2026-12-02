import sys
import os
from turtle import distance

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../..')))

from mylib.input import input, input_raw

file = os.path.dirname(__file__) + "/input_exemple.txt"
# file = os.path.dirname(__file__) + "/input_test.txt"
file = os.path.dirname(__file__)+"/input.txt"

# logfile = os.path.dirname(__file__)+"/log_test.txt"

order = "roygbv"

debug = 0

def common(program):
    total_distance = 0
    distance = 0
    
    for i, char in enumerate(program):
        distance_to_red = int(order.find(char))
        distance_to_red_previous_char = int(order.find(program[i-1])) if i > 0 else 0

        if distance_to_red > distance_to_red_previous_char if distance_to_red_previous_char is not None else False:
            distance = distance_to_red - distance_to_red_previous_char
        elif distance_to_red < distance_to_red_previous_char:
            distance = distance_to_red + (6 - distance_to_red_previous_char)
        else:
            distance = 6

        total_distance += distance

    return total_distance


def first():
    program = [c for line in input(file) for c in line]
  
    print(f"Total distance: {common(program)}")

def second():
    new_order = "rvbgyo"
    program = [c for line in input(file) for c in line]
    program.sort(key=new_order.index)

    print(f"Total distance: {common(program)}")

first()
second()
