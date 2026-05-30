# def least_frequent_number(numbers):
#     count = {}
#     for num in numbers:
#         if num in count:
#             count[num] += 1
#         else:
#             count[num] = 1
#     min_count = None
#     least_frequent = None
#     for num in count:
#         if min_count is None or count[num]<min_count:
#             min_count = count[num]
#             least_frequent = num
#     return least_frequent
# print(least_frequent_number([1, 2,2,3,3,3]))

"""find duplicate numbers"""
# def check_duplicates(nums):
#     count = {}
#     for num in nums:
#         if num in count:
#             count[num] += 1
#         else :
#             count[num] = 1
#     result = []
#     for num in count:
#         if count[num] > 1:
#             result.append(num)
#     return result
# print(check_duplicates([1, 2, 3, 4, 5, 6, 7,7,8, 8, 9, 10]))

"""count how many duplicates exist"""
# def count_duplicate_numbers(numbers):
#     count = {}
#     for num in numbers:
#         if num in count:
#             count[num] += 1
#         else:
#             count[num] = 1
#     count_duplicates = 0
#     for num in count:
#         if count[num] > 1:
#             count_duplicates += 1
#     return count_duplicates
# print(count_duplicate_numbers([1, 2, 3, 4, 5, 6,6,6,7, 7, 8, 9, 10]))

"""count freqency of charecter in a word"""
# def count_char(word):
#     count = {}
#     for char in word:
#         if char in count:
#             count[char] += 1
#         else:
#             count[char] = 1
#     return count
# print(count_char("hello"))

"""count most freqent char in a word"""
def count_most_freq_char(word):
    count = {}
    for char in word:
        if char in count:
            count[char] += 1
        else:
            count[char] = 1
    max_count = 0
    most_frequent = None
    for char in count:
        if count[char] > max_count:
            max_count = count[char]
            most_frequent = char

    return most_frequent
print(count_most_freq_char("apple"))