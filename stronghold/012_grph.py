"""
Problem: Building an overlap graph O_k for a set of DNA strings in FASTA format.

Given: A collection of DNA strings in FASTA format having total length at most 10 kbp.
Return: The adjacency list corresponding to O_3. You may return edges in any order.
"""

from utils.file_reader import read_fasta

def build_grph(records: dict, k: int) -> list[tuple[str, str]]:
    edges = []
    for tail_id, tail_seq in records.items():
        for head_id, head_seq in records.items():
            if (tail_seq != head_seq) and (tail_seq[-k:] == head_seq[:k]):
                edges.append((tail_id, head_id))
    return edges

if __name__ == '__main__':
    sample = {'Rosalind_0498':'AAATAAA','Rosalind_2391':'AAATTTT','Rosalind_2323':'TTTTCCC',
              'Rosalind_0442':'AAATCCC','Rosalind_5013':'GGGTGGG'}
    assert build_grph(sample,3) == [('Rosalind_0498', 'Rosalind_2391'),('Rosalind_0498', 'Rosalind_0442'),('Rosalind_2391', 'Rosalind_2323')]
    data = read_fasta('../data/rosalind_grph.txt')
    result = build_grph(data,3)
    for i in result:
        print(i[0],i[1])
