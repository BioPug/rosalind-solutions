"""
Problem: Count the number of distinct RNA strings that translate into a given protein string? modulo 1 000 000,
taking into account the three possible stop codons.

Given: A protein string of length at most 1000 aa.

Return: The total number of different RNA strings from which the protein could have been translated, modulo 1 000 000.
(Don't neglect the importance of the stop codon in protein translation.)
"""

from utils.file_reader import read_text
from utils.bio_tables import RNA_CODON_TABLE

def count_rna_variants(string: str) -> int:
    codon_count = {}
    res = 1
    for i in RNA_CODON_TABLE.values():
        if i in codon_count:
            codon_count[i] += 1
        else:
            codon_count[i] = 1
    for x in string:
        res = (res * codon_count[x]) % 1000000
    return (res * 3) % 1000000

if __name__ == '__main__':
    assert count_rna_variants('MA') == 12
    data = read_text("../data/rosalind_mrna.txt")
    print(count_rna_variants(data))