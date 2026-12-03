def string_reverse(str2):
    rstr1 = ""
    index = len(str2)
    while index > 0:
        rstr1 += str2[index-1]
        index -=1
    return rstr1


str2 = string_reverse("live desserts")
print (str2)