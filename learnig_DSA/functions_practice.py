# def list_sum(lst):
#     total = 0
#     for num in lst:
#         total += num
#     return total
# print("the sum of the given list is :  ", list_sum([10,20,30]))

"""Count Vowels (as function)"""
# def count_vowels(s):
#     count = 0
#     for letter in s :
#         if letter in 'aeiou':
#             count += 1
#     return count
# print(count_vowels('programming'))

"""Find Second Largest Number"""
# def sec(numbers):
#     largest = numbers[0]
#     sec = numbers[0]
#     for num in numbers:
#         if num > largest:
#             sec = largest
#             largest = num
#         elif num > sec and num != largest:
#             sec = num
#     return sec
# print(sec([4,3,5,8,6,2,]))

"""Count numbers less than 10"""
# def list_a(numbers):
#     count = 0
#     for i in numbers:
#         if i < 10:
#             count += 1
#     return count
# print(list_a([5,12,3,20,7]))

"""Find largest number (as function)"""
# def largest(lst):
#     largest = lst[0]
#     for i in lst:
#         if i > largest:
#             largest = i
#     return largest
# print(largest([3,7,2,9,5]))

"""Count uppercase letters"""
# def upper_case_count (string):
#     count = 0
#     for letter in string:
#         if letter.isupper():
#             count += 1
#     return count
# print(upper_case_count('NaMrAtA'))

"""Find difference between largest and smallest"""
# def difference (numbers):
#     largest = numbers[0]
#     smallest = numbers[0]
#     for num in numbers:
#         if num > largest:
#             largest = num
#         if num < largest :
#             smallest = num
#     return largest - smallest
#
# print(difference([4,3,5,8,6,2,]))

"""Return largest AND smallest"""
# def small_big(number):
#     small = number[0]
#     big = number[0]
#     for num in number:
#         if num > big:
#             big = num
#         if num < small:
#             small = num
#     return big, small
# big , small = small_big([2,3,5,8,6,2])
# print("largest:", big)
# print("smallest:", small)

