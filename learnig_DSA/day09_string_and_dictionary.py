"""freqency of uppercase"""

def freqency_uppercase(numbers):
    count = 0
    for num in numbers:
        if num.isupper():
            count += 1
    return count
print(freqency_uppercase("DFDret"))

"""Count frequency of numbers in a list"""

def count_frequency(numbers):
    frequency = {}
    for num in numbers:
        if num in frequency:
            frequency[num] += 1
        else:
            frequency[num] = 1
    return frequency
print(count_frequency([1,2,2,3,4,5,6,7]))
