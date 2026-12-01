birthDay = input("What is your day of brith (e.g. 26): ")
birthMonth = input("What is your month of birth (e.g. june) ")
birth = birthMonth.strip().lower() + str(birthDay)

def constellation(month, dayBegin, dayEnd):
    constDays = []
    for day in range(dayBegin,dayEnd+1):
        constDays.append(month + str(day))    
    return constDays

dict_const = {}
dict_const["Aries"] = constellation("march", 21, 31) + constellation("april",1,19)
dict_const["Taurus"] = constellation("april", 20, 30) + constellation("may",1,20)
dict_const["Gemini"] = constellation("may", 21, 31) + constellation("june",1,20)
dict_const["Cancer"] = constellation("june", 21, 30) + constellation("july",1,22)
dict_const["Leo"] = constellation("july", 23, 31) + constellation("august",1,22)
dict_const["Virgo"] = constellation("august", 23, 31) + constellation("september",1,22)
dict_const["Libra"] = constellation("september", 23, 30) + constellation("october",1,22)
dict_const["Scorpio"] = constellation("october", 23, 31) + constellation("november",1,21)
dict_const["Sagittarius"] = constellation("november", 22, 30) + constellation("december",1,21)
dict_const["Capricorn"] = constellation("december", 22, 31) + constellation("january",1,19)
dict_const["Aquarius"] = constellation("january", 20, 31) + constellation("february",1,18)
dict_const["Pisces"] = constellation("february", 19, 28) + constellation("march",1,20)

for key in dict_const:
    if birth in dict_const[key]:
        print(f"Your astrological sign is {key}")
        break
