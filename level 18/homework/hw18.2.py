# https://www.codewars.com/kata/5813d19765d81c592200001a/train/python


#In this kata you get the start number and the end number of a region and should return the count of all numbers except numbers with a 5 in it. The start and the end number are both inclusive!

def dont_give_me_five(start,end):
    answer = 0
    for number in range(start, end):
        text = str(number)
        if "5" not in text:
            answer = answer + 1
    if "5" not in str(end):
        answer = answer + 1

    return answer
    
