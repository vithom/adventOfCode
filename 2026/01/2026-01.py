import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../..')))

from mylib.input import input, input_raw

file = os.path.dirname(__file__) + "/input_exemple.txt"
# file = os.path.dirname(__file__) + "/input_test.txt"
file = os.path.dirname(__file__)+"/input.txt"

# logfile = os.path.dirname(__file__)+"/log_test.txt"

debug = 0

def common():
    list = input(file)
    
    from collections import Counter
    return Counter(list).most_common()

def first():
    list = common()
    classement = list[:3]
    
    product = 1
    for valeur, nb in classement:
        product *= int(valeur)

    print("Product of top 3 values:", product)

def second():
    list = common()
    classement = list[-3:]

    product = 1
    for valeur, nb in classement:
        product *= int(valeur)

    print("Product of least 3 values:", product)

first()
second()
