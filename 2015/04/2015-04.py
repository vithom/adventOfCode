# import sys
# import os

# sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../..')))

# from mylib.input import input

# file = os.path.dirname(__file__)+"/input.txt"

import hashlib


secret_key = "ckczppom"

def first():
    n = 0

    while hashlib.md5((secret_key + str(n)).encode()).hexdigest()[:5] != "00000":
        n += 1

    print("First part result:", n)

def second():
    n = 0

    while hashlib.md5((secret_key + str(n)).encode()).hexdigest()[:6] != "000000":
        n += 1

    print("Second part result:", n)

first()
second()