def count_words(words):
    count = {}
    for letter in words:
        if letter in count:
            count[letter] = count[letter] + 1
        else:
            count[letter] = 1
    return count

def is_anagram(s, t):
   count1 = count_words(s)
   count2 = count_words(t)
   return count1 == count2

print(is_anagram("listen", "silent"))    # True
print(is_anagram("anagram", "nagaram"))  # True
print(is_anagram("rat", "car"))          # False
print(is_anagram("aab", "abb"))          # False