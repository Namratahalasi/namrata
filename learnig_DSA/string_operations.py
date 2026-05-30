"""strings"""


"""Largest number (function)"""
# def largest(number):
#     largest = number[0]
#     for max in number:
#         if max > largest:
#             largest = max
#     return largest
# print(largest([9,2,7,4,1]))

"""Count words in a sentence"""
# def count_words(text):
#     count = 0
#     for word in text.split():
#         count += 1
#     return count
# print(count_words(("i love python programming")))

"""Find longest word"""
# def count_words(words):
#     length = words[0]
#     for word in words.split():
#         if len(word) > len(length):
#             length = word
#     return length
# print(count_words(("i love programming")))
# print(count_words(("python is powerful")))

"""Count words that start with a vowel"""
# def count_words_vowel(text):
#     count = 0
#     words = text.split()
#     for word in words:
#         if word[0].lower() in 'aeiou':
#             count += 1
#     return count
# print(count_words_vowel("apple banana orange egg"))

"""Reverse EACH word (not whole sentence)"""
# def reverse_sentence(text):
#     words = text.split()
#     reversed_words = []
#     for word in words:
#         reversed_words.append(word[::-1])
#     return ' '.join(reversed_words)
# print(reverse_sentence(input("Enter a sentence: ").lower()))

"""Find shortest word"""
# def count_words(text):
#     words = text.split()
#     shortest = words[0]
#     for word in words:
#         if len(word) < len(shortest):
#             shortest = word
#     return shortest
# print (count_words("i love python programing"))