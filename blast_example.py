"""
blast_example.py

Small example of running BLAST via Biopython and parsing the XML results.

Notes:
- Requires: biopython
- Requires internet access
- NCBI may throttle requests; use responsibly and avoid repeated automated runs.

This script is provided as an educational demo (not production code).
"""

from __future__ import annotations

def main() -> None:
    from Bio.Blast import NCBIWWW
    from Bio.Blast import NCBIXML

    dna_sequence = (
        "ATGGCCATTGTAATGGGCCGCTGAAAGGGTGCCCGATAG"
    )

    # blastn against nt (example)
    result_handle = NCBIWWW.qblast("blastn", "nt", dna_sequence)

    blast_records = NCBIXML.parse(result_handle)

    # Print top 3 alignments from the first record
    record = next(blast_records)
    for i, alignment in enumerate(record.alignments[:3], start=1):
        print(f"[{i}] {alignment.title}")
        hsp = alignment.hsps[0]
        print("  Length:", alignment.length)
        print("  Score :", hsp.score)
        print("  E-val :", hsp.expect)
        print("  Identities:", hsp.identities)
        print()

if __name__ == "__main__":
    main()
