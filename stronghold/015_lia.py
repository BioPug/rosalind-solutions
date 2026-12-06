"""
Problem: Calculate the probability that at least N organisms of genotype Aa Bb will belong to the K-th generation of a family tree.
Each offspring has genotype Aa Bb with probability 1/4, independently of all others.

Given: Two positive integers k(k≤7) and N(N≤2**k). In this problem, we begin with Tom, who in the 0th generation has genotype Aa Bb.
Tom has two children in the 1st generation, each of whom has two children, and so on. Each organism always mates with an organism having genotype Aa Bb.

Return: The probability that at least N Aa Bb organisms will belong to the k-th generation of Tom's family tree
(don't count the Aa Bb mates at each level). Assume that Mendel's second law holds for the factors.
"""

from utils.file_reader import read_lines

def probability(generations: int, min_qnt: int) -> float:
    offsprings = 2**generations
    result = 1
    counter = 1
    for i in range(min_qnt):
        step = (counter * ((1/4)**i)) * ((3/4)**(offsprings - i))
        result -= step
        counter = (counter * (offsprings-i))//(i+1)
    return result

if __name__ == "__main__":
    assert round(probability(2,1),3) == 0.684
    data = read_lines("../data/rosalind_lia.txt")
    a,b = map(int, data[0].split())
    print(probability(a,b))

