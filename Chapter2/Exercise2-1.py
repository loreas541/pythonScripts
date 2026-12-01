str = input("Write a sentence: ")
print(str.upper(), str.lower())

sequence = "MAGHILVTY"
motif = "HIL"

position = sequence.find(motif) + 1
print(position)

alphabet = "abcdefghijklmnopqrstuvwxyz"
cleave = "de"; 
print(alphabet.split(cleave))