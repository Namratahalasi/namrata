"""Find the character with highest frequency"""
def highest_frequency(words):
    frequency = {}
    max_char = 0
    max_count = 0
    for word in words:
        if word not in frequency:
            frequency[word] = 1
        else:
            frequency[word] += 1
    for  key in frequency:
        if frequency[key] > max_count:
            max_count = frequency[key]
            max_char = key

    return max_char
print(highest_frequency("banannna"))

"""Remove duplicates from a list"""
def remove_duplicates(numbers):
    result = []
    for number in numbers:
        if number not in result:
            result.append(number)
    return result
print(remove_duplicates([1,3,4,4,5,5,6]))