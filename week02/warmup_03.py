counts = {"cat": 2, "the": 3, "sat": 1, "mat": 1}

def most_common(counts):
    max_count = 0
    max_words = ""
    for word, count in counts.items():
        if count > max_count:
            max_count = count
            max_words = word
    return max_words

def count_words(text):
    words = text.split()
    count = {}
    for word in words:
        if word in count:
            count[word] = count[word] + 1
        else:
            count[word] = 1
    return count

print(most_common(counts))   # the
print(most_common(count_words("the cat sat on the mat the cat was happy")))