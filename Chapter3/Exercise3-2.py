import random
randnumber = random.randint(1,9)
while True:
    number = int(input("Guess a number between 1 and 9: "))
    if number == randnumber:
        print(f"Yes {randnumber} that's the number")
        break



