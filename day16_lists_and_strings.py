"""Find the smallest odd number in a list"""
def smallest_odd_number(numbers):

    smallest_odd_number = None

    for num in numbers:
        if num % 2 == 1:
            if smallest_odd_number is None or num < smallest_odd_number:
                smallest_odd_number = num

    return smallest_odd_number
print(smallest_odd_number([2,3,4,5,6,7,8]))

"""Count words with more than 3 letters"""
def count_words(sentence):
    count = 0
    words = sentence.split()
    for word in words:
        if len(word) > 3:
            count += 1

    return count
print(count_words("hello world is god"))
