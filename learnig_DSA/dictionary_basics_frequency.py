"""Count frequency of all numbers"""
# def count_frequency(numbers):
#     count = {}
#     for num in numbers:
#         if num in count:
#             count[num] += 1
#         else:
#             count[num] = 1
#     return count
# print(count_frequency([1,10,10]))

"""find most frequent numbers (using dictionary)"""
# def count_frequency(numbers):
#     count = {}
#     for number in numbers:
#         if number in count:
#             count[number] += 1
#         else:
#             count[number] = 1
#     max_count = 0
#     max_frequency = None
#
#     for number in count:
#         if count[number] > max_count:
#             max_count = count[number]
#             max_frequency = number
#     return max_frequency
# print(count_frequency([1,10,10]))

"""Count unique numbers"""
# def count_unique(numbers):
#     count = {}
#     for number in numbers:
#         if number in count:
#             count[number] += 1
#         else :
#             count[number] = 1
#     return len(count)
# print(count_unique([1,22,22,333,333]))

"""find numbers that only appear once"""
def count_numbers(numbers):
    count = {}
    for number in numbers:
        if number in count:
            count[number] += 1
        else:
            count[number] = 1
    result = []
    for number in count:
        if count[number]==1:
            result.append(number)
    return result
print(count_numbers([1,2,3,4,4,5,5]))

