import numpy as np
from pprint import pprint

def make_hours():
    return np.arange(0, 24, 3).tolist()


def vector_report(values):
    arr = np.array(values, dtype=float)
    return {
        'third': float(arr[2]),
        'last': float(arr[-1]),
        'middle': arr[2:6].tolist(),
        'every_second': arr[::2].tolist(),
        'reversed': arr[::-1].tolist()
        }


def change_vector(values):
    val_copy1 = np.array(values, dtype=float).copy()
    val_copy1[2:5] = 99
    val_copy1[1::2] = -1
    return val_copy1.tolist()


def cap_above(values, limit):
    arr = np.array(values)
    arr[arr > limit] = limit
    return arr.tolist()


def celsius_to_fahrenheit(values):
    arr = np.array(values)
    fahrenheit = arr * 9 / 5 + 32
    return fahrenheit.tolist()


# vector = make_hours() 
# vector_new = change_vector(vector)   
# vector_cap = cap_above(vector, 30)
# vector_c = celsius_to_fahrenheit(vector)

# pprint(vector_report(vector)) 
# print(vector)
# print(vector_new)
# print(vector_cap)
# print(vector_c)
