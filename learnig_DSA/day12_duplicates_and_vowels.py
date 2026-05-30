"""Find all repeating numbers in a list"""
def duplicate_numbers(numbers):
    seen = []
    duplicates = []
    for number in numbers:
        if number in seen:
            duplicates.append(number)
        if number not in seen:
            seen.append(number)

    return duplicates
print(duplicate_numbers([1,2,2,3,4,4,5,5,6,7,8,9]))

"""Count how many words start with a vowel"""
def count_vowels(words):
    count = 0
    word = words.split()
    for letter in word:
        if letter[0].lower() in 'aeiou':
            count += 1
    return count
print(count_vowels('apple is a  fruit'))