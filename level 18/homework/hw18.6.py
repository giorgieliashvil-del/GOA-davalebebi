# https://www.codewars.com/kata/51f2b4448cadf20ed0000386/train/python


# Complete the function/method so that it returns the url with anything after the anchor (#) removed.


def remove_url_anchor(url):
    result = ""
    for i in url:
        if i == "#":
            break
        result = result + i
    return result
        