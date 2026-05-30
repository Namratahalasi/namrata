"""find the smallest positive number missing from a list"""
def find_smallest_positive(numbers):
    number = numbers.sort()
    smallest = 1
    for number in numbers:
        if number == smallest:
            smallest += 1
    return smallest
print(find_smallest_positive([1,2,4]))