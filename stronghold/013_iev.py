"""
Problem: Calculate the expected number of offspring with the dominant phenotype (given 2 offspring per couple)
based on the counts of 6 types of mating pairs: AA-AA, AA-Aa, AA-aa, Aa-Aa, Aa-aa, aa-aa.

Given: Six nonnegative integers, each of which does not exceed 20,000. The integers correspond to the number of couples in a population possessing each genotype pairing for a given factor.
In order, the six given integers represent the number of couples having the following genotypes: AA-AA, AA-Aa, AA-aa, Aa-Aa, Aa-aa, aa-aa.
Return: The expected number of offspring displaying the dominant phenotype in the next generation, under the assumption that every couple has exactly two offspring.
"""

from utils.file_reader import read_lines

def expected_number(geotypes: list[int]) -> float:
    probs = [1.0, 1.0, 1.0, 0.75, 0.5, 0.0]
    return sum(i * x for i, x in zip(geotypes, probs)) * 2

if __name__ == "__main__":
    assert expected_number([1, 0, 0, 1, 0, 1]) == 3.5
    data = read_lines("../data/rosalind_iev.txt")
    print(expected_number([int(x) for x in data[0].split()]))

