# https://www.codewars.com/kata/566fc12495810954b1000030/train/python

# Take an integer n (n >= 0) and a digit d (0 <= d <= 9) as an integer.

#Square all numbers k (0 <= k <= n) between 0 and n.

#Count the numbers of digits d used in the writing of all the k**2.

#Implement the function taking n and d as parameters and returning this count.


def nb_dig(n, d):
    count = 0
    
    for number in range(0, n + 1):
        squared_number = str(number ** 2)
        
        count += squared_number.count(str(d))
    
    return count