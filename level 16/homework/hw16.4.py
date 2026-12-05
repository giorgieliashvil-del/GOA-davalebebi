# https://www.codewars.com/kata/558fc85d8fd1938afb000014/train/python



# Create a function that returns the sum of the two lowest positive numbers given an array of minimum 4 positive integers. No floats or non-positive integers will be passed.

#For example, when an array is passed like [19, 5, 42, 2, 77], the output should be 7.

#[10, 343445353, 3453445, 3453545353453] should return 3453455.





def sum_two_smallest_numbers(numbers):
    smallest = numbers[0]
    second_smallest = numbers[1]

    if second_smallest < smallest:
        smallest, second_smallest = second_smallest, smallest

    for num in numbers[2:]:
        if num < smallest:
            second_smallest = smallest
            smallest = num
        elif num < second_smallest:
            second_smallest = num

    return smallest + second_smallest
