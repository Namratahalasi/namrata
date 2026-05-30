"""Count odd numbers in a list"""
def odd_numbers(numbers):
    count = 0
    for number in numbers:
        if number % 2 == 1:
            count += 1
    return count
print(odd_numbers([1,2,3,4,5,6,7,8,9]))

"""Find all pairs whose sum equals a target"""
def find_pairs(numbers, target):
    pairs = []
    for i in range( len(numbers)):
        for j in range (i + 1, len(numbers)):
            if numbers[i] + numbers[j]==target:

                pairs.append((numbers[i],numbers[j]))
    return pairs
print(find_pairs([1,2,3,4,5,6,7,8,9], 9))
