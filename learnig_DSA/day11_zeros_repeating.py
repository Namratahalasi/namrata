""""Move all zeros to the end"""
def move_zeros(numbers):
    result = []
    zeros = 0

    for number in numbers:
        if number != 0:
            result.append(number)
        else:
            zeros += 1
    result.extend([0]*zeros)
    return result

print(move_zeros([1,2,3,4,5,0,6,0,7,0,0]))

"""Find the first repeating character"""
def find_repeating(text):

    seen =[]
    for char in text:
        if char in seen:
            return char

        else:
            seen.append(char)
    return seen
print(find_repeating("abccdefg"))

