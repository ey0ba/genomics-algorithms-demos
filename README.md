# Genomics Algorithms and Sequence Analysis Demos

## Overview
This repository contains small, self-contained Python notebooks and scripts demonstrating
core concepts in sequence analysis and computational genomics.  
The focus is on understanding and implementing fundamental algorithms and data structures
used in bioinformatics, rather than reproducing full-scale production tools.

All examples use synthetic or publicly available toy data and are intended for
educational and research-preparatory purposes.

---

## Contents

### 1. FASTA / FASTQ Parsing and Quality Scoring
**`01_fasta_fastq_parsing.ipynb`**

- Parsing FASTA and FASTQ formatted text
- Handling sequence and quality strings
- Phred+33 quality score conversion
- Mean and per-base quality summaries

Demonstrates practical handling of raw sequencing read formats.

---

### 2. k-mer Indexing and Approximate Matching
**`02_kmer_index_and_approx_match.ipynb`**

- k-mer indexing using sorted lists and binary search
- Approximate pattern matching by pattern segmentation
- Spaced subsequence indexing (spaced seeds)
- Verification of candidate matches with mismatch thresholds

Illustrates algorithmic acceleration techniques for sequence matching.

---

### 3. Overlap Graphs and OLC Assembly Concepts
**`03_overlap_graph_and_olc_demo.ipynb`**

- Overlap detection between reads
- Construction of directed overlap graphs
- Greedy layout strategies
- Simple superstring assembly

Explores core ideas behind Overlap–Layout–Consensus (OLC) genome assembly methods.

---

### 4. Pattern Matching Algorithms (Optional)
**`04_pattern_matching_naive_bm.ipynb`**

- Naive exact pattern matching
- Alignment and comparison counting
- Boyer–Moore–Horspool pattern matching

Provides insight into classical string matching algorithms and their efficiency.

---

### 5. BLAST Exploration (Optional)
**`blast_example.py`**

- Running BLAST queries using Biopython
- Parsing BLAST XML results
- Extracting top alignments and summary statistics

This script is included as an exploratory example and requires internet access.
NCBI usage policies should be respected.

---

## Purpose
The purpose of this repository is to demonstrate:
- Understanding of genomic data formats
- Implementation of core sequence analysis algorithms
- Algorithmic thinking applied to biological sequences
- Preparation for research in bioinformatics and computational genomics

This code is intended for learning, demonstration, and portfolio use.

---

## Requirements
- Python 3.9+
- Standard Python libraries
- Jupyter Notebook (for `.ipynb` files)

Optional:
- `biopython` (for `blast_example.py`)

---

## Notes on Data and Ethics
- No patient data or institution-specific data are included
- All examples use synthetic or minimal demonstration sequences
- Code is written for clarity and reproducibility, not clinical deployment

---

## Author
**Eyob Assefa Betiru**  
Pharmacist and public health researcher with interests in clinical data analysis,
sequence analysis, and applied health and genomic analytics.

ORCID: https://orcid.org/0000-0002-0644-1814
