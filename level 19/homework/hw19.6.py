# https://www.codewars.com/kata/544aed4c4a30184e960010f4/train/python

# Create a function named divisors/Divisors that takes an integer n > 1 and returns an array with all of the integer's divisors(except for 1 and the number itself), from smallest to largest. If the number is prime return the string '(integer) is prime' (null in C#, empty table in COBOL) (use Either String a in Haskell and Result<Vec<u32>, String> in Rust).





def divisors(integer):
    result = []
    
    for i in range(2, integer):
        if integer % i == 0:
            result.append(i)
    if len(result) > 0:
        return result
    else:
        return str(integer) + " is prime"