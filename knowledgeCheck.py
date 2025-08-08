# Solution - Even or odd - https://www.codewars.com/kata/53da3dbb4a5168369a0000fe
def even_or_odd(number):
    return "Even" if number % 2 == 0 else "Odd"

# Solution - Convert a Number to a String - https://www.codewars.com/kata/5265326f5fda8eb1160004c8
def number_to_string(num):
    return str(num);

# Solution - Vowel Count (if you want to try a challenge with loops!) - https://www.codewars.com/kata/54ff3102c1bad923760001f3
def get_count(sentence):
    count = 0
    my_list = ['a', 'e', 'i', 'o', 'u']

    for char in sentence:
        if char in my_list:
            count = count + 1
    
    return count