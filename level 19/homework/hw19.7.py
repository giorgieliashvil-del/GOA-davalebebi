# https://www.codewars.com/kata/563cf89eb4747c5fb100001b/train/python



# The museum of incredibly dull things wants to get rid of some exhibits. Miriam, the interior architect, comes up with a plan to remove the most boring exhibits. She gives them a rating, and then removes the one with the lowest rating.

# However, just as she finished rating all exhibits, she's off to an important fair, so she asks you to write a program that tells her the ratings of the exhibits after removing the lowest one. Fair enough.

def remove_smallest(numbers):
    new_list = []
    for i in numbers:
        new_list.append(i)
        
    if len(new_list) == 0:
        return new_list
    lowest = min(new_list)
    new_list.remove(lowest)
    return new_list

