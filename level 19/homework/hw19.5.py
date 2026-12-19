# https://www.codewars.com/kata/5259b20d6021e9e14c0010d4/train/python

# Complete the function that accepts a string parameter, and reverses each word in the string. All spaces in the string should be retained.

def reverse_words(text):
    words = text.split (" ")
    reversed_words = []
    
    for i in words:
        reversed_words.append(i[::-1])
        
    return " ".join(reversed_words)
