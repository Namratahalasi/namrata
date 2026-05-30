"""Find the second largest number in a list"""
def second_largest_number(numbers):
    first_largest_number = numbers[0]
    second_largest_number = numbers[0]
    for number in numbers:

        if number > second_largest_number:
            second_largest_number = first_largest_number
            first_largest_number = number
        elif number < first_largest_number and number != first_largest_number:
            second_largest_number = number
    return second_largest_number
print(second_largest_number([1,2,3,4,5,5,6,7]))

"""Reverse words in a sentence"""
def reverse_sentence(sentence):
    sentence = sentence.split()
    reversed_sentence = sentence[::-1]
    return" " .join(reversed_sentence)
print(reverse_sentence("Hello World"))