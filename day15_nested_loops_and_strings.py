"""Find the largest odd number in a list"""
def largest_odd_number(numbers):
    largest_odd = 0
    for number in numbers:
        if number % 2 != 0:
            largest_odd = max(largest_odd, number)
    return largest_odd
print(largest_odd_number([1,2,3,4,5,6,7,8,9,11]))

"""Count how many times each word appears in a sentence"""
def find_pairs(sentence):

    frequency = {}
    words = sentence.split ()
    for word in words:
        if word in frequency:
            frequency[word]+= 1
        else:

            frequency[word] = 1
    return frequency
print(find_pairs("python is fun python is esy"))