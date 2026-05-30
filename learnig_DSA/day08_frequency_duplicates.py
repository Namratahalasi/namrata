"""first non repeted letter"""
# def find_non_Duplicates(letters):
#     frequency = {}
#     for char in letters:
#         if char in frequency:
#             frequency[char]+=1
#         else:
#             frequency[char]=1
#     for char in letters:
#         if frequency[char]==1:
#             return char
# print(find_non_Duplicates("aabbccddeefgf"))

"""find the sum of all duplicates"""
def find_sum_of_Duplicates(numbers):
    sum = 0
    duplicates = []
    for num in numbers:
        if numbers.count(num) > 1 and not num in duplicates:
            duplicates.append(num)
    for num in duplicates:
        sum += num
    return sum
print(find_sum_of_Duplicates([1,2,3,4,4,5,5]))
