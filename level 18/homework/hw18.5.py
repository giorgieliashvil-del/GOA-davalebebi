# https://www.codewars.com/kata/586f6741c66d18c22800010a/train/python

# our task is to write a function which returns the sum of a sequence of integers.

#The sequence is defined by 3 non-negative values: begin, end, step.

#If begin value is greater than the end, your function should return 0. If end is not the result of an integer number of steps, then don't add it to the sum. See the 4th example below.

def sequence_sum(begin_number, end_number, step):
    if begin_number > end_number:
        return 0

    total = 0

    for number in range(begin_number, end_number + 1, step):
        total = total + number

    return total