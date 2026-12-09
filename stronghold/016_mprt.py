"""
Problem: Retrieve each protein from the input in the UniProt database and determine whether  it possesses the N-glycosylation motif N{P}[ST]{P};
then report the 1-based positions of all occurrences of the motif in the protein.

Given: At most 15 UniProt Protein Database access IDs.

Return: For each protein possessing the N-glycosylation motif, output its given access ID
followed by a list of locations in the protein string where the motif can be found.
"""

from utils.file_reader import read_fasta, read_lines
from urllib.request import urlretrieve
import os
import re

def find_protein_motif(seq:str) -> list[int]:
    pattern = r'(?=N[^P][ST][^P])'
    position = [i.start() + 1 for i in re.finditer(pattern, seq)]
    return position

if __name__ == '__main__':
    assert find_protein_motif('MNSTSONTSET') == [2, 7]
    data = read_lines("../data/rosalind_mprt.txt")
    for x in data:
        accession = x.split('_')[0]
        url = f'https://rest.uniprot.org/uniprotkb/{accession}.fasta'
        path, _= urlretrieve(url)
        records = read_fasta(path)
        os.remove(path)
        for v in records.values():
            res = find_protein_motif(v)
            if res:
                print(x,' '.join(map(str,res)),sep='\n')

