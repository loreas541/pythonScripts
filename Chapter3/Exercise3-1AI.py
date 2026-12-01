SIGNS = [
    # (sign, month, first day)  -- each sign runs until the next one starts
    ("Capricorn", 1, 1),
    ("Aquarius", 1, 20),
    ("Pisces", 2, 19),
    ("Aries", 3, 21),
    ("Taurus", 4, 20),
    ("Gemini", 5, 21),
    ("Cancer", 6, 21),
    ("Leo", 7, 23),
    ("Virgo", 8, 23),
    ("Libra", 9, 23),
    ("Scorpio", 10, 23),
    ("Sagittarius", 11, 22),
    ("Capricorn", 12, 22),
]

MONTHS = ["january", "february", "march", "april", "may", "june", "july",
          "august", "september", "october", "november", "december"]

#gradually check if date is later than the one in the sign
#When comparing tuples you first check first elements if that is
#true -> expression is true otherwise check seconds elements and so on
def get_sign(month, day):
    result = None
    for sign, m, d in SIGNS:
        if (month, day) >= (m, d):
            result = sign
    return result


day = int(input("Day of birth (e.g. 26): "))
month = MONTHS.index(input("Month of birth (e.g. june): ").strip().lower()) + 1

print(get_sign(month, day))