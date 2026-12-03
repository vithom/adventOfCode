import itertools
import re
import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../..')))

from mylib.input import input

file = os.path.dirname(__file__)+"/input.txt"
# file = os.path.dirname(__file__)+"/input_exemple.txt"

def first():
    lines = input(file)
    nice_count = 0

    for line in lines:
        if "ab" in line or "cd" in line or "pq" in line or "xy" in line:
            continue
        else:
            if any(line.count(c*2) for c in "abcdefghijklmnopqrstuvwxyz") and sum(line.count(c) for c in "aeiou") >= 3:
                nice_count += 1
                continue
    
    print("1st part: nice count:", nice_count)

def second():
    lines = input(file)
    nice_count = 0

    for line in lines:
        if (any(re.search(rf"{c}.{c}", line) for c in "abcdefghijklmnopqrstuvwxyz")) and any(re.search(rf"{a}{b}.*{a}{b}|{b}{a}.*{b}{a}", line) for a, b in itertools.combinations_with_replacement("abcdefghijklmnopqrstuvwxyz", 2)):
            print(f"Nice line: {line}")
            nice_count += 1
            continue
    
    print("2nd part: nice count:", nice_count)

first()
second()