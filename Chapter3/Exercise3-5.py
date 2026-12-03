given_list = [1,4,9,16,25,36,49,64,81,100]

even_list = [i for i in given_list if i % 2 == 0]
print(f"Even list: {even_list}")

birth_years = [1990,1995,1990,1991,1992,1991]
ages = [2026 - i for i in birth_years]
print(f"Ages: {ages}")