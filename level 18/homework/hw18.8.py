# https://www.codewars.com/kata/5264d2b162488dc400000001/train/python

# Write a function that takes in a string of one or more words, and returns the same string, but with all words that have five or more letters reversed (just like the name of this kata). Strings passed in will consist of only letters and spaces. Words will be separated by exactly one space. There will be no leading or trailing spaces.



def spin_words(sentence):
    sentence_array = sentence.split()
    result = []
    
    for word in sentence_array:
        if len(word) >= 5:
            result.append(word[::-1])
        else:
            result.append(word)
    
    return " ".join(result)


