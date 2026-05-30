"""Sum of list (again)"""


# list_a = [10,20,30]
# total = 0
# for num in list_a:
#     total += num
# print(total)

# def sum_list(number):
#     total = 0
#     for num in number:
#         total += num
#     return total
# print(sum_list([10,20,30]))
# print(sum_list([10,20,30,40]))

"""Count consonents (revise)"""
# def count_consonants(text):
#     vowels = "aeiouAEIOU"
#     count=0
#     for letter in text:
#         if letter.isalpha() and letter not in vowels:
#             count+=1
#     return count
# print(count_consonants(input("enter the word : ")))

# def count_consonants(text):
#
#     count=0
#     for letter in text:
#         if letter.isalpha() and letter.lower() not in "aeiou":
#             count+=1
#     return count
# print(count_consonants(input("enter the word : ")))

"""Find smallest number in list"""

# number = [10,3,5,1,8]
# min = number[0]
# for n in number:
#     if n < min:
#         min = n
# print(min)

"""Find average of list"""

#number = [10,20,30]
#total = 0
#for n in number:
#    total += n
#average = total / len(number)
#print(average)

"""Count even & odd numbers"""

# number = (1,2,3,4,5)
# even = 0
# odd = 0
#
# for num in number:
#     if num % 2 == 0:
#         even += 1
#
#     else:
#         odd += 1
#
# print("even = ", even)
# print("odd = ", odd)

"""Reverse string WITHOUT slicing"""

# text = input("enter the word : ")
# reverese_string = ""
#
# for i  in range(len(text)-1,-1,-1):
#     reverese_string += text[i]
# print(reverese_string)

text = input("enter the word : ")
reverese_string = ""
for letter in text:
    reverese_string = letter +reverese_string
print(reverese_string)



