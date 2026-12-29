dna_seq = input("Enter DNA sequence: ")

def get_base_counts(dna):
    counts = {'A': 0, 'T': 0, 'G': 0, 'C': 0}
    for base in dna:
        counts[base] += 1
    return counts

def get_base_frequencies(dna):
    counts = get_base_counts(dna)
    return {base: count*1.0/len(dna) for base, count in counts.items()}

print("\nCalculate base frequencies: ")
print(get_base_frequencies(dna_seq))