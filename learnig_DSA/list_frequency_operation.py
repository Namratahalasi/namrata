"""count how many times 5 appears"""
# def count_duplicates(nums):
#     count = 0u
#     for num in nums:
#         if num == 5 :
#             count += 1
#     return count
# print(count_duplicates([1,2,3,4,5,5,5]))

"""count occurrences of a chosen number"""
# def count_occurrences(nums,target):
#     count = 0
#     for num in nums:
#         if num == target:
#             count += 1
#     return count
# print(count_occurrences([1,2,3,4,5,2,2,2],2))

"""Find most frequent numbers"""
# def most_frequent(nums):
#     max_count = 0
#     most_frequent = 0
#     for num in nums:
#         count = 0
#         for num2 in nums:
#             if num == num2:
#                 count += 1
#         if count > max_count:
#             max_count = count
#             most_frequent = num
#     return most_frequent
# print(most_frequent([1,2,3,4,5,6,6,7,8,9]))

"""Count total unique numbers"""
# def count_uniques(nums):
#     result = []
#     for num in nums:
#         if num not in result:
#             result.append(num)
#     return result
# print(count_uniques([1,2,3,4,5,4,5]))

"""Find first repeating numbers"""
# def first_repeating(nums):
#     seen = []
#     for num in nums:
#         if num in seen:
#             return num
#         else:
#             seen.append(num)
#     return None
# print(first_repeating([7,8,9,7,8]))

"""reviton"""
# def most_frequent(nums):
#     max_count = 0
#     most_frequent = 0
#     for num in nums:
#         count = 0
#         for num2 in nums:
#             if num == num2:
#                 count += 1
#         if count > max_count:
#             max_count = count
#             most_frequent = num
#     return most_frequent
# print(most_frequent([1,2,2,3,3,3]))

# def first_repeting(nums):
#     seen = []
#     for num in nums:
#         if num in seen:
#             return num
#         else:
#             seen.append(num)
#     return None
# print(first_repeting([1,2,3,4,5]))
