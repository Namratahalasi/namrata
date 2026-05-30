"""count even numbers"""
def count_even_numbers(nums):
    count=0
    for num in nums:
        if num%2==0:
            count+=1
    return count
print(count_even_numbers([1,2,3,4,5]))

"""find largest nuber in the list"""
def largest_number(nums):
    largest = 0
    for num in nums:
        if num>largest:
            largest=num
    return largest
print(largest_number([1,2,3,4,5,8]))

"""find smallest number in the list"""
def smallest_number(nums):
    smallest = nums[0]
    for num in nums:
        if num<smallest:
            smallest=num
    return smallest
print(smallest_number([1,2,3,4,5,8]))

"""count odd numbers"""
def count_odd_numbers(nums):
    count=0
    for num in nums:
        if num%2!=0:
            count+=1
    return count
print(count_odd_numbers([1,2,3,4,5,8]))