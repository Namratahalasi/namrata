# """check if number exists"""
# def check_number(number,target):
#     for num in number:
#         if num ==target :
#             return True
#     return False
# print(check_number([1,2,3],6))

"""sum of numbers"""
# def number_sum(nums):
#
#     sum = 0
#     for num in nums:
#         sum += num
#     return sum
# print(number_sum([1,2,3,4,5,6,7,8,9]))

"""smallest number"""
# def smallest(nums):
#     smallest = nums[0]
#     for num in nums:
#         if num < smallest:
#             smallest = num
#     return smallest
# print(smallest([1,2,3,4,5,6]))

# """smallest number"""
# def smallest_number(numbers):
#     smallest = numbers[0]
#     for num in numbers:
#         if num < smallest:
#             smallest = num
#     return smallest
# print(smallest_number([1,2,3,4,5]))
#
# """count even numbers"""
# def count_numbers(numbers):
#     count = 0
#     for num in numbers:
#         if num % 2 == 0:
#             count += 1
#     return count
# print(count_numbers([1,2,3,4,5]))

"""check if its a plaindrome """
# def check_plaindrome(number):
#     if number == number[::-1]:
#         return True
#     else:
#         return False
# print(check_plaindrome([1,2,3,2,1]))
#
"""second largest number"""
# def second_largest_number(number):
#     first_largest = number[0]
#     second_largest = number[0]
#     for num in number:
#         if num > first_largest:
#             second_largest = first_largest
#             first_largest = num
#         elif num > second_largest:
#             second_largest = num
#
#
#     return second_largest
# print(second_largest_number([2,3,8,7,9]))

# """cheack wehtehr the givin number is prime no or not"""
# def prime_number(number):
#     if number > 1:
#         for i in range(2,number):
#             if number % i == 0:
#                 return False
#
#         return True
# print(prime_number(4))
#
# """sum for all even numbers"""
# def sum_even_numbers(number):
#     total = 0
#     for i in number:
#         if i % 2 == 0:
#             total += i
#     return total
# print(sum_even_numbers([1,2,3,4,5]))


"""check if the vowels"""
# def check_vowels(words):
#     for char in words:
#         if char in 'aeiou':
#             return True
#
#     return False
# print(check_vowels('trp'))
#
"""find the largest even number"""
# def find_largest_even_number(numbers):
#     largest_even_number = 0
#     for number in numbers:
#         if number % 2 == 0 and number > largest_even_number:
#             largest_even_number = number
#     return largest_even_number
# print(find_largest_even_number([1, 2, 3, 4, 5, 6, 7, 8, 9, 10,12,13]))


"""Count frequency of each character in a string"""
# def count_frequency(string):
#     frequency = {}
#     for char in string:
#         if char in frequency:
#             frequency[char] += 1
#         else:
#             frequency[char] = 1
#     return frequency
# print(count_frequency("namrta"))

"""Find duplicate numbers in a list"""
# def duplicate_number(numbers):
#     duplicate = []
#     for number in numbers:
#         if numbers.count(number) > 1:
#             if number not in duplicate:
#                 duplicate.append(number)
#
#     return duplicate
# print(duplicate_number([1, 2, 2, 3, 4, 5, 6, 7, 8, 9, 10]))


