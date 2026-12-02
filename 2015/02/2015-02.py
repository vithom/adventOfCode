import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../..')))

from mylib.input import input

file = os.path.dirname(__file__)+"/input.txt"

def first():
    presents = input(file)

    total = 0
    for p in presents:
        l,w,h = map(int, p.split('x'))
        surface_area = 2*l*w + 2*w*h + 2*h*l
        smallest_side = min(l*w, w*h, h*l)
        
        total += surface_area + smallest_side

    print("Total wrapping paper needed:", total)

def second():
    presents = input(file)
    total = 0
    for p in presents:
        l,w,h = map(int, p.split('x'))
        perimeter = 2*min(l+w, w+h, h+l)
        volume = l*w*h
        
        total += perimeter + volume

    print("Total ribbon needed:", total)

first()
second()