#!/usr/bin/env python3
"""Add See Also cross-references to chapters that lack them."""

import os

CHAPTERS_DIR = "chapters"

# See Also entries keyed by chapter filename (without .tex)
# Each entry is a list of (label, description) tuples
SEE_ALSO = {
    "1966_perlis": [
        ("1977_backus", "Backus's BNF and FP extend Perlis's vision of programming language design"),
        ("1984_wirth", "Wirth's Pascal embodies Perlis's ideas about structured languages"),
    ],
    "1967_wilkes": [
        ("1973_bachman", "Bachman's data models build on Wilkes's EDSAC storage innovations"),
        ("1983_ritchie_thompson", "UNIX file systems are descendants of Wilkes's stored-program architecture"),
    ],
    "1968_hamming": [
        ("1974_knuth", "Knuth's algorithm analysis provides the mathematical rigor Hamming sought"),
        ("1995_blum", "Blum's complexity theory extends Hamming's error-correcting framework"),
    ],
    "1969_minsky": [
        ("2018_hinton", "Hinton's deep learning revival addresses the limitations Minsky identified"),
        ("2018_lecun", "LeCun's convolutional networks overcome the perceptron limitations Minsky proved"),
        ("2024_barto_sutton", "Reinforcement learning addresses Minsky's frames problem"),
    ],
    "1970_wilkinson": [
        ("1974_knuth", "Knuth's numerical analysis extends Wilkinson's work on matrix computation"),
        ("2021_dongarra", "Dongarra's linear algebra libraries build on Wilkinson's foundation"),
    ],
    "1971_mccarthy": [
        ("1978_floyd", "Floyd's semantics formalize the programs McCarthy described"),
        ("1980_hoare", "Hoare's axiomatic semantics formalize McCarthy's proof techniques"),
    ],
    "1973_bachman": [
        ("1981_codd", "Codd's relational model replaced Bachman's navigational approach"),
        ("1998_gray", "Gray's transaction processing extends Codd's relational model"),
        ("2014_stonebraker", "Stonebraker's Ingres implements and extends Codd's model"),
    ],
    "1976_rabin_scott": [
        ("1985_karp", "Karp's complexity reductions build on Rabin and Scott's automata theory"),
        ("1993_hartmanis_stearns", "Hartmanis and Stearns's complexity classes extend automata theory"),
    ],
    "1978_floyd": [
        ("1980_hoare", "Hoare's axiomatic semantics provides the formal foundation for Floyd's method"),
        ("1996_pnueli", "Pnueli's temporal logic extends Floyd's verification to concurrent systems"),
    ],
    "1979_iverson": [
        ("1974_knuth", "Knuth's algorithm analysis complements Iverson's notational approach"),
        ("2020_aho_ullman", "Aho and Ullman's compiler theory uses Iverson's formalism"),
    ],
    "1984_wirth": [
        ("1974_knuth", "Knuth's analysis informs Wirth's language design choices"),
        ("1977_backus", "Backus's FP offers a different approach to programming language design"),
        ("1983_ritchie_thompson", "UNIX was written in C, which evolved from Wirth's structured programming ideas"),
    ],
    "1986_hopcroft_tarjan": [
        ("1985_karp", "Karp's reductions often use graph algorithms from Hopcroft and Tarjan"),
        ("2000_yao", "Yao's algorithmic contributions extend graph-theoretic methods"),
    ],
    "1987_cocke": [
        ("1974_knuth", "Knuth's compiler theory provides the foundation Cocke built on"),
        ("2006_allen", "Allen's compiler optimizations extend Cocke's global optimization"),
        ("2020_aho_ullman", "Aho and Ullman's Dragon Book formalizes compiler theory Cocke pioneered"),
    ],
    "1989_kahan": [
        ("1982_cook", "Cook's complexity theory underlies the computational cost of floating-point"),
        ("1974_knuth", "Knuth's numerical analysis addresses the same precision issues Kahan formalized"),
    ],
    "1990_corbato": [
        ("1992_lampson", "Lampson's work on systems builds on Corbato's time-sharing innovations"),
        ("2009_thacker", "Thacker's Alto extends Corbato's interactive computing vision"),
    ],
    "1991_milner": [
        ("1996_pnueli", "Pnueli's temporal logic complements Milner's process calculus"),
        ("2013_lamport", "Lamport's TLA+ provides another approach to concurrent system specification"),
    ],
    "1992_lampson": [
        ("1998_gray", "Gray's transaction processing builds on Lampson's system design principles"),
        ("2009_thacker", "Thacker's work at PARC extended Lampson's vision"),
    ],
    "1993_hartmanis_stearns": [
        ("1985_karp", "Karp's NP-completeness results connect to Hartmanis and Stearns's complexity classes"),
        ("2023_widgerson", "Wigderson's complexity theory extends their foundational work"),
    ],
    "1994_reddy": [
        ("2018_hinton", "Hinton's deep learning approach to AI contrasts with REDDY's knowledge-based methods"),
        ("2024_barto_sutton", "Reinforcement learning offers a data-driven alternative to REDDY's expert systems"),
    ],
    "1995_blum": [
        ("1993_hartmanis_stearns", "Hartmanis and Stearns's complexity classes frame Blum's speedup theorem"),
        ("2023_widgerson", "Wigderson's work on average-case complexity extends Blum's framework"),
    ],
    "1997_engelbart": [
        ("2016_berners_lee", "Berners-Lee's web builds on Engelbart's hypertext and interactive computing vision"),
        ("2003_kay", "Kay's Dynabook concept parallels Engelbart's augmentation vision"),
    ],
    "1998_gray": [
        ("1981_codd", "Gray's ACID transactions extend Codd's relational model"),
        ("2014_stonebraker", "Stonebraker's databases implement Gray's transaction concepts"),
    ],
    "1999_brooks": [
        ("1972_dijkstra", "Dijkstra's structured programming addresses the complexity Brooks analyzed"),
        ("2008_liskov", "Liskov's abstraction principles help manage the complexity Brooks identified"),
    ],
    "2000_yao": [
        ("1985_karp", "Karp's complexity reductions complement Yao's algorithmic lower bounds"),
        ("1974_knuth", "Knuth's analysis techniques are used in Yao's algorithmic work"),
    ],
    "2001_dahl_nygaard": [
        ("2003_kay", "Kay's Smalltalk extends the object-oriented paradigm Dahl and Nygaard created"),
        ("2008_liskov", "Liskov's ADTs provide the theoretical foundation for object-oriented design"),
    ],
    "2005_naur": [
        ("1974_knuth", "Knuth's algorithm analysis complements Naur's view of software development"),
        ("1999_brooks", "Brooks's analysis of software complexity echoes Naur's programming-as-theory-building"),
    ],
    "2006_allen": [
        ("1987_cocke", "Cocke's global optimization extends Allen's dataflow analysis"),
        ("1974_knuth", "Knuth's compiler theory provides the foundation Allen built on"),
    ],
    "2007_clarke_emerson_sifakis": [
        ("1972_dijkstra", "Dijkstra's verification foundations enabled model checking"),
        ("1996_pnueli", "Pnueli's temporal logic is the specification language model checkers verify against"),
        ("2013_lamport", "Lamport's TLA+ provides an alternative verification approach"),
    ],
    "2009_thacker": [
        ("1990_corbato", "Corbato's time-sharing innovations paved the way for Thacker's Alto"),
        ("1992_lampson", "Lampson and Thacker collaborated on the Alto at PARC"),
    ],
    "2010_valiant": [
        ("1995_blum", "Blum's complexity theory provides the framework for Valiant's PAC learning"),
        ("2011_pearl", "Pearl's probabilistic reasoning complements Valiant's learning theory"),
    ],
    "2011_pearl": [
        ("2018_hinton", "Hinton's neural networks and Pearl's causal inference address different aspects of AI"),
        ("2024_barto_sutton", "Reinforcement learning combines Pearl's probabilistic models with decision-making"),
    ],
    "2012_goldwasser_micali": [
        ("2002_rsa", "RSA's public-key cryptography provides the foundation for zero-knowledge proofs"),
        ("2015_diffie_hellman", "Diffie-Hellman key exchange enables Goldwasser-Micali's secure protocols"),
    ],
    "2013_lamport": [
        ("1972_dijkstra", "Dijkstra's concurrency foundations underlie Lamport's distributed systems work"),
        ("1998_gray", "Gray's transaction processing is verified using Lamport's TLA+"),
    ],
    "2014_stonebraker": [
        ("1981_codd", "Codd's relational model is the foundation for Ingres and Postgres"),
        ("1998_gray", "Gray's transaction processing extends Codd's model as implemented by Stonebraker"),
    ],
    "2017_hennessy_patterson": [
        ("1983_ritchie_thompson", "UNIX's performance on different architectures motivated the RISC revolution"),
        ("1974_knuth", "Knuth's algorithm analysis informs the performance tradeoffs Hennessy and Patterson studied"),
    ],
    "2019_catmull": [
        ("2019_hanrahan", "Hanrahan's rendering work extends Catmull's graphics innovations"),
        ("2003_kay", "Kay's GUI vision required the graphics technology Catmull pioneered"),
    ],
    "2019_hanrahan": [
        ("2019_catmull", "Catmull's rendering innovations laid the groundwork for Hanrahan's physically-based rendering"),
    ],
    "2020_aho_ullman": [
        ("1974_knuth", "Knuth's compiler theory is the foundation Aho and Ullman extended"),
        ("1977_backus", "Backus's BNF grammar formalism is used in Aho and Ullman's parser theory"),
    ],
    "2021_dongarra": [
        ("1970_wilkinson", "Wilkinson's numerical analysis is the foundation Dongarra's libraries build on"),
        ("1974_knuth", "Knuth's algorithm analysis informs Dongarra's performance optimization"),
    ],
    "2022_metcalfe": [
        ("2016_berners_lee", "Berners-Lee's web runs on networks built with Metcalfe's Ethernet"),
        ("2004_cerf_kahn", "Cerf and Kahn's TCP/IP and Metcalfe's Ethernet together define modern networking"),
    ],
    "2023_widgerson": [
        ("1993_hartmanis_stearns", "Hartmanis and Stearns's complexity classes are the foundation Wigderson extended"),
        ("1995_blum", "Blum's complexity theory connects to Wigderson's work on average-case complexity"),
    ],
}

def add_see_also():
    for chapter_file, refs in SEE_ALSO.items():
        filepath = os.path.join(CHAPTERS_DIR, f"{chapter_file}.tex")
        if not os.path.exists(filepath):
            print(f"SKIP: {filepath} not found")
            continue
        
        with open(filepath, 'r') as f:
            content = f.read()
        
        if "See Also" in content:
            print(f"SKIP: {chapter_file} already has See Also")
            continue
        
        # Build the See Also subsection
        items = []
        for label, desc in refs:
            items.append(f"    \\item \\textbf{{\\hyperref[chap:{label}]{{{label}}}}} --- {desc}")
        
        see_also = "\\subsection{See Also}\nThe following chapters explore related ideas:\n\\begin{itemize}\n"
        see_also += "\n".join(items)
        see_also += "\n\\end{itemize}\n"
        
        # Insert before Impact Today section
        insert_before = r"\section{Impact Today}"
        if insert_before not in content:
            print(f"SKIP: {chapter_file} has no Impact Today section")
            continue
        
        new_content = content.replace(insert_before, see_also + "\n" + insert_before)
        
        with open(filepath, 'w') as f:
            f.write(new_content)
        
        print(f"ADDED: {chapter_file}")

if __name__ == "__main__":
    add_see_also()
