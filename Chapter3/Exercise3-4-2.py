input_words = ["abc", "xyz","aba","1221"]
count = 0
good_words = []
for i in input_words:
    if len(i) >= 2 and i[0] == i[-1]:
        count += 1
        good_words.append(i)
print(f"Number of strings: {count}")
print(f"List of these words: {good_words}")