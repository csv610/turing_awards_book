#!/usr/bin/env python3
"""Add index entries to all chapters."""
import os
import re

CHAPTERS_DIR = "chapters"

# Map of chapter files to their laureate names and key terms
CHAPTER_INDEX = {
    "00_alan_turing": {
        "people": ["Turing, Alan"],
        "terms": ["Turing machine", "Entscheidungsproblem", "Turing test", "halting problem", "morphogenesis"]
    },
    "1966_perlis": {
        "people": ["Perlis, Alan"],
        "terms": ["compiler", "FORTRAN", "ALGOL"]
    },
    "1967_wilkes": {
        "people": ["Wilkes, Maurice"],
        "terms": ["EDSAC", "microprogramming", "subroutine library"]
    },
    "1968_hamming": {
        "people": ["Hamming, Richard"],
        "terms": ["Hamming code", "error-correcting code", "Hamming distance"]
    },
    "1969_minsky": {
        "people": ["Minsky, Marvin"],
        "terms": ["perceptron", "neural network", "AI winter", "frame problem"]
    },
    "1970_wilkinson": {
        "people": ["Wilkinson, James"],
        "terms": ["backward error analysis", "numerical linear algebra", "LAPACK"]
    },
    "1971_mccarthy": {
        "people": ["McCarthy, John"],
        "terms": ["LISP", "time-sharing", "formal verification"]
    },
    "1972_dijkstra": {
        "people": ["Dijkstra, Edsger"],
        "terms": ["structured programming", "semaphore", "GOTO", "program verification", "weakest precondition", "Dining Philosophers"]
    },
    "1973_bachman": {
        "people": ["Bachman, Charles"],
        "terms": ["navigational database", "CODASYL", "data model"]
    },
    "1974_knuth": {
        "people": ["Knuth, Donald"],
        "terms": ["Big O notation", "The Art of Computer Programming", "TeX", "asymptotic analysis", "LR parser", "literate programming"]
    },
    "1975_newell_simon": {
        "people": ["Newell, Allen", "Simon, Herbert"],
        "terms": ["Physical Symbol System", "cognitive science", "problem solving"]
    },
    "1976_rabin_scott": {
        "people": ["Rabin, Michael", "Scott, Dana"],
        "terms": ["finite automaton", "non-determinism", "automata theory"]
    },
    "1977_backus": {
        "people": ["Backus, John"],
        "terms": ["BNF", "FORTRAN", "functional programming", "FP"]
    },
    "1978_floyd": {
        "people": ["Floyd, Robert"],
        "terms": ["Floyd-Warshall", "program verification", "parsing"]
    },
    "1979_iverson": {
        "people": ["Iverson, Kenneth"],
        "terms": ["APL", "array programming", "J"]
    },
    "1980_hoare": {
        "people": ["Hoare, Tony"],
        "terms": ["Hoare logic", "CSP", "null reference", "quicksort", "axiomatic semantics"]
    },
    "1981_codd": {
        "people": ["Codd, Edgar"],
        "terms": ["relational model", "SQL", "normalization", "database", "relational algebra"]
    },
    "1982_cook": {
        "people": ["Cook, Stephen"],
        "terms": ["NP-completeness", "P vs NP", "SAT", "polynomial-time reduction"]
    },
    "1983_ritchie_thompson": {
        "people": ["Ritchie, Dennis", "Thompson, Ken"],
        "terms": ["UNIX", "C language", "operating system", "pipe"]
    },
    "1984_wirth": {
        "people": ["Wirth, Niklaus"],
        "terms": ["Pascal", "Modula", "Oberon", "compiler"]
    },
    "1985_karp": {
        "people": ["Karp, Richard"],
        "terms": ["NP-completeness", "reduction", "combinatorial optimization"]
    },
    "1986_hopcroft_tarjan": {
        "people": ["Hopcroft, John", "Tarjan, Robert"],
        "terms": ["graph algorithm", "planarity testing", "depth-first search"]
    },
    "1987_cocke": {
        "people": ["Cocke, John"],
        "terms": ["compiler optimization", "dataflow analysis", "RISC"]
    },
    "1988_sutherland": {
        "people": ["Sutherland, Ivan"],
        "terms": ["Sketchpad", "head-mounted display", "computer graphics"]
    },
    "1989_kahan": {
        "people": ["Kahan, William"],
        "terms": ["floating-point", "IEEE 754", "numerical analysis"]
    },
    "1990_corbato": {
        "people": ["Corbato, Fernando"],
        "terms": ["time-sharing", "Multics", "CTSS"]
    },
    "1991_milner": {
        "people": ["Milner, Robin"],
        "terms": ["ML", "type inference", "pi-calculus", "CCS", "Hindley-Milner"]
    },
    "1992_lampson": {
        "people": ["Lampson, Butler"],
        "terms": ["operating system", "Xerox Alto", "writable control store"]
    },
    "1993_hartmanis_stearns": {
        "people": ["Hartmanis, Juris", "Stearns, Richard"],
        "terms": ["computational complexity", "complexity class", "space complexity"]
    },
    "1994_feigenbaum": {
        "people": ["Feigenbaum, Edward"],
        "terms": ["expert system", "MYCIN", "knowledge engineering"]
    },
    "1994_reddy": {
        "people": ["Reddy, Raj"],
        "terms": ["natural language processing", "speech recognition", "Shakey"]
    },
    "1995_blum": {
        "people": ["Blum, Manuel"],
        "terms": ["complexity theory", "Blum speedup", "interactive proof"]
    },
    "1996_pnueli": {
        "people": ["Pnueli, Amir"],
        "terms": ["temporal logic", "model checking", "program verification"]
    },
    "1997_engelbart": {
        "people": ["Engelbart, Douglas"],
        "terms": ["hypertext", "mouse", "Mother of All Demos", "augmentation"]
    },
    "1998_gray": {
        "people": ["Gray, Jim"],
        "terms": ["transaction", "ACID", "database", "write-ahead log"]
    },
    "1999_brooks": {
        "people": ["Brooks, Fred"],
        "terms": ["Mythical Man-Month", "No Silver Bullet", "software engineering"]
    },
    "2000_yao": {
        "people": ["Yao, Andrew"],
        "terms": ["complexity theory", "randomized algorithm", "lower bound"]
    },
    "2001_dahl_nygaard": {
        "people": ["Dahl, Ole-Johan", "Nygaard, Kristen"],
        "terms": ["object-oriented programming", "Simula", "class", "inheritance"]
    },
    "2002_rsa": {
        "people": ["Rivest, Ronald", "Shamir, Adi", "Adleman, Leonard"],
        "terms": ["RSA", "public-key cryptography", "factoring", "digital signature"]
    },
    "2003_kay": {
        "people": ["Kay, Alan"],
        "terms": ["Smalltalk", "object-oriented programming", "Dynabook", "Squeak"]
    },
    "2004_cerf_kahn": {
        "people": ["Cerf, Vint", "Kahn, Bob"],
        "terms": ["TCP/IP", "internet", "packet switching", "protocol"]
    },
    "2005_naur": {
        "people": ["Naur, Peter"],
        "terms": ["BNF", "software engineering", "programming as theory-building"]
    },
    "2006_allen": {
        "people": ["Allen, Frances"],
        "terms": ["compiler optimization", "dataflow analysis", "automatic parallelization"]
    },
    "2007_clarke_emerson_sifakis": {
        "people": ["Clarke, Edmund", "Emerson, E. Allen", "Sifakis, Joseph"],
        "terms": ["model checking", "temporal logic", "state explosion"]
    },
    "2008_liskov": {
        "people": ["Liskov, Barbara"],
        "terms": ["abstract data type", "Liskov Substitution Principle", "CLU", "SOLID"]
    },
    "2009_thacker": {
        "people": ["Thacker, Charles"],
        "terms": ["Xerox Alto", "Ethernet", "bitmap display"]
    },
    "2010_valiant": {
        "people": ["Valiant, Leslie"],
        "terms": ["PAC learning", "computational complexity", "probabilistic algorithm"]
    },
    "2011_pearl": {
        "people": ["Judea Pearl"],
        "terms": ["Bayesian network", "causal inference", "do-calculus", "belief propagation"]
    },
    "2012_goldwasser_micali": {
        "people": ["Goldwasser, Shafi", "Micali, Silvio"],
        "terms": ["zero-knowledge proof", "probabilistic encryption", "interactive proof"]
    },
    "2013_lamport": {
        "people": ["Lamport, Leslie"],
        "terms": ["TLA+", "Paxos", "logical clock", "LaTeX"]
    },
    "2014_stonebraker": {
        "people": ["Stonebraker, Michael"],
        "terms": ["Ingres", "Postgres", "PostgreSQL", "database"]
    },
    "2015_diffie_hellman": {
        "people": ["Diffie, Whitfield", "Hellman, Martin"],
        "terms": ["Diffie-Hellman", "public-key cryptography", "key exchange", "discrete logarithm"]
    },
    "2016_berners_lee": {
        "people": ["Berners-Lee, Tim"],
        "terms": ["World Wide Web", "HTML", "HTTP", "URI", "hypertext"]
    },
    "2017_hennessy_patterson": {
        "people": ["Hennessy, John", "Patterson, David"],
        "terms": ["RISC", "pipeline", "computer architecture", "Amdahl's Law"]
    },
    "2018_hinton": {
        "people": ["Hinton, Geoffrey"],
        "terms": ["deep learning", "backpropagation", "neural network", "dropout", "capsule network"]
    },
    "2018_lecun": {
        "people": ["LeCun, Yann"],
        "terms": ["convolutional neural network", "deep learning", "image recognition"]
    },
    "2018_bengio": {
        "people": ["Bengio, Yoshua"],
        "terms": ["attention mechanism", "transformer", "deep learning", "representation learning"]
    },
    "2019_catmull": {
        "people": ["Catmull, Ed"],
        "terms": ["computer graphics", "texture mapping", "subdivision surface", "rendering"]
    },
    "2019_hanrahan": {
        "people": ["Hanrahan, Pat"],
        "terms": ["physically based rendering", "ray tracing", "global illumination"]
    },
    "2020_aho_ullman": {
        "people": ["Aho, Alfred", "Ullman, Jeffrey"],
        "terms": ["compiler", "Dragon Book", "type inference", "automata theory"]
    },
    "2021_dongarra": {
        "people": ["Dongarra, Jack"],
        "terms": ["BLAS", "LAPACK", "linear algebra", "high-performance computing"]
    },
    "2022_metcalfe": {
        "people": ["Metcalfe, Robert"],
        "terms": ["Ethernet", "networking", "Metcalfe's Law"]
    },
    "2023_widgerson": {
        "people": ["Wigderson, Avi"],
        "terms": ["complexity theory", "PCP theorem", "zero knowledge", "randomness"]
    },
    "2024_barto_sutton": {
        "people": ["Barto, Andrew", "Sutton, Richard"],
        "terms": ["reinforcement learning", "temporal difference", "multi-armed bandit", "Q-learning"]
    },
    "2025_bennett_brassard": {
        "people": ["Bennett, Charles", "Brassard, Gilles"],
        "terms": ["quantum computing", "BB84", "quantum key distribution", "quantum cryptography"]
    },
}

def add_index_entries():
    for chapter_file, data in CHAPTER_INDEX.items():
        filepath = os.path.join(CHAPTERS_DIR, f"{chapter_file}.tex")
        if not os.path.exists(filepath):
            print(f"SKIP: {filepath} not found")
            continue
        
        with open(filepath, 'r') as f:
            content = f.read()
        
        # Skip if already has index entries
        if r"\index{" in content:
            print(f"SKIP: {chapter_file} already has index entries")
            continue
        
        # Add index entry for people at the first mention in the chapter
        for person in data.get("people", []):
            # Add after the chapter title
            pattern = r"(\\chapter\{[^}]*\})"
            replacement = r"\1\n\\index{" + person + "}"
            content = re.sub(pattern, replacement, content, count=1)
        
        # Add index entries for key terms
        # We'll add these at the end of the chapter before Open Questions
        terms = data.get("terms", [])
        if terms:
            index_entries = "\n".join([f"\\index{{{term}}}" for term in terms])
            # Insert before \section{Open Questions} or at end
            insert_before = r"\section{Open Questions}"
            if insert_before in content:
                content = content.replace(insert_before, index_entries + "\n\n" + insert_before)
            else:
                # Add at end of file
                content = content.rstrip() + "\n\n" + index_entries + "\n"
        
        with open(filepath, 'w') as f:
            f.write(content)
        
        print(f"ADDED: {chapter_file}")

if __name__ == "__main__":
    add_index_entries()
