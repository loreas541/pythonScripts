def getDNAlibrary():
    DNA = input("Enter DNA sequence: ")
    dict = {"A": 0, "T": 0, "G": 0, "C": 0}
    for i in DNA:
        dict[i] += 1

    return dict

def basefreq(dict):
    new_dict = dict
    total = sum(dict.values())
    for i in dict.keys():
        new_dict[i] = round(new_dict[i] / total, 2)
    return new_dict

dict = getDNAlibrary()
print(basefreq(dict))
