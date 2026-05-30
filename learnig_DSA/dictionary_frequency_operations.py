"""Find Number with Highest Frequency"""



def count_numbers(numbers):
    count = {}
    for number in numbers:

        if number in count:
            count[number] += 1
        else:
            count[number] = 1

    max_count = 0
    most_frequent = 0
    for num in count:
        if count[num] > max_count:
            max_count = count[num]
            most_frequent = num
    return most_frequent
print(count_numbers([1, 2, 3,3,3,3, 4, 5, 6,6, 7, 8, 9, 10]))
