"""Reverse full sentence"""
# def reverse_sentence(sentence):
#     word = sentence.split()
#     reversed_word = []
#     for rev in word :
#         reversed_word.append(rev[::-1])
#     return ' '.join(reversed_word)
# print(reverse_sentence('hello world'))

"""Count digits in string"""
# def count_digits(text):
#     count = 0
#     for letter in text:
#         if letter.isdigit():
#             count += 1
#     return count
# print(count_digits(input("Enter a sentence: ").strip()))

"""Count Spaces"""
# def count_space(text):
#     count = 0
#     for space in text:
#         if space == " ":
#             count += 1
#     return count
# print(count_space("i love python"))
# print(count_space("i love python"))

"""Count Spaces"""
# def count_vowels(text):
#     count = 0
#     for char in text:
#         if char in "aeiouAEIOU":
#             count += 1
#     return count
# print(count_vowels("programming"))

"""Count Consonants"""
def count_consonants(text):
    count = 0
    for char in text:
        if char not in 'aeiouAEIOU':
            count += 1
    return count
print(count_consonants('namrata'))