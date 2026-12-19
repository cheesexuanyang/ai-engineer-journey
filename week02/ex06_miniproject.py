text = "the cat sat on the mat the cat was happy"

def count_words(text):
    words = text.split()
    count = {}
    for word in words:
        if word in count:
            count[word] = count[word] + 1
        else:
            count[word] = 1
    return count

def most_common(counts):
    max_count = 0
    max_word = ""
    for word, count in counts.items():
        if count > max_count:
            max_count = count
            max_word = word
    return max_word
    
result = count_words(text)
top = most_common(result) 
print(result)
print(top)

   