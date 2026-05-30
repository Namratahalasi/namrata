"""find smallest missing positive number"""
# def missing_number(numbers):
#     number = numbers.sort()
#     smallest = 1
#     for number in numbers:
#         if number==smallest:
#             smallest +=1
#     return smallest
# print(missing_number([3,4,-1,1]))

"""check if the list is sorted"""
# def list_sorted(numbers):
#     for i in range(len(numbers)-1):
#         if numbers[i] > numbers[i+1]:
#             return False
#     return True
# print(list_sorted([1,2,3]))

 """find pair with target sum"""
# def pair_sum(nums,target):
#     for i in range(len(nums)):
#         for j in range(i+1, len(nums)):
#             if nums[i] + nums[j] == target:
#                 return nums[i], nums[j]
#     return None
# print(pair_sum([1, 2, 3, 4, 5, 6,7,8] ,9))