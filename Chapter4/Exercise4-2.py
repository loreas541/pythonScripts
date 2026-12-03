
def split_combine():
    separator = input("Type a character to separate a sequence of words: ")
    str = input("Type a character sequence of words to sort and join again: ")
    parts = str.split(separator)
    parts.sort()
    return separator.join(parts)


print(split_combine())