"""
Problem: Find the longest common substring shared by all strings in the given DNA collection.

Given: A collection of k (k≤100) DNA strings of length at most 1 kbp each in FASTA format.
Return: The longest common substring of the collection. (If multiple solutions exist, you may return any single solution.)
"""

from utils.file_reader import read_fasta

def longest_common_substring(seq:list[str]) -> str:
    short = min(seq, key=len)
    for i in reversed(range(1,len(short)+1)):
        for k in range(len(short)-i+1):
            common = short[k:k+i]
            if all(common in s for s in seq):
                return common
    return ""

if __name__ == "__main__":
    assert len(longest_common_substring(['GATTACA','TAGACCA','ATACA'])) == 2
    data = read_fasta("../data/rosalind_lcsm.txt")
    print(longest_common_substring(list(data.values())))




