# https://www.codewars.com/kata/545a4c5a61aa4c6916000755/train/python

# As a part of this Kata, you need to create a function that when provided with a triplet, returns the index of the numerical element that lies between the other two elements.

#The input to the function will be an array of three distinct numbers (Haskell: a tuple).

def gimme(input_array):
    a = input_array[0]
    b = input_array[1]
    c = input_array[2]

    if (b < a < c) or (c < a < b):
        return 0

    if (a < b < c) or (c < b < a):
        return 1

    return 2
