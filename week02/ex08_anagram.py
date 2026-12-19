def count_letter(words):
    count = {}
    for letters in words:
        if letters in count:
            count[letters] = count[letters] + 1
        else:
            count[letters] = 1
    return count

def is_anagram(s, t): 
    result = count_letter(s)
    results = count_letter(t)
    return result == results  

print(is_anagram("listen", "silent"))    # True
print(is_anagram("anagram", "nagaram"))  # True
print(is_anagram("rat", "car"))          # False
print(is_anagram("aab", "abb"))          # False

