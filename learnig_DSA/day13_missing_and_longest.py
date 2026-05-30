"""Find the missing number"""
def missing_number(number):
    n = len(number)+1
    expected_sum = n * (n + 1) //2
    actual_sum = sum(number)
    return expected_sum - actual_sum
print(missing_number([1,2,3,5]))

"""Find the longest word in a sentence"""
def longest_word(sentences):
    longest_word = ''
    max_len = 0
    words = sentences.split()
    for word in words:
        if len(word) > max_len:
            max_len = len(word)
            longest_word = word
    return longest_word
print(longest_word("i love apple"))