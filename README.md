# The Giants of Computing: A History of the Turing Award

![Front Cover](frontpage.png)

A comprehensive history of the ACM A.M. Turing Award — computing's highest honor — covering 64 award-profile chapters from 1966 to 2025, plus an Alan Turing prologue.

## About

This book profiles Turing Award laureates through a pedagogical template designed to take readers from first encounter to genuine understanding. The 64 award-profile chapters follow the same structure; the Alan Turing prologue is a standalone historical introduction:

1. **The Problem** — The specific challenge the laureate confronted
2. **Before** — The state of the field before their contribution
3. **The Breakthrough** — The "Aha!" moment
4. **How It Works** — Concrete walkthroughs of the mechanism
5. **Tools and Systems** — Languages, algorithms, protocols they built
6. **Impact Today** — Why this matters now
7. **What [Name] Got Wrong** — Honest assessment of limitations
8. **References** — Key papers and further reading
9. **Exercises** — Problems to rewire your mental model
10. **Open Questions** — What remains unsolved

## Structure

```
turing_book.tex          # Main document
chapters/
  00_alan_turing.tex     # Prologue
  1966_perlis.tex        # 1960s chapters
  ...
  2025_bennett_brassard.tex  # 2020s chapters
frontpage.png            # Cover image
```

## Building

Requires a LaTeX distribution (TeX Live, MiKTeX, or MacTeX).

```bash
pdflatex turing_book.tex
pdflatex turing_book.tex  # Second pass for cross-references
```

## Highlights

- **65 chapters**: 64 award profiles plus an Alan Turing prologue
- **Per-chapter bibliographies** with foundational papers and modern references
- **Connections appendix** tracing intellectual threads across decades (Theory, Programming Languages, AI, Systems, Graphics)
- **Relevancy table** showing how each laureate's work shapes 2026
- **Glossary** of key terms referenced throughout

## Decades Covered

| Decade | Topics | Chapters |
|--------|--------|----------|
| 1960s | Foundational theory, early AI, error-correcting codes | 4 |
| 1970s | Programming languages, algorithms, databases | 10 |
| 1980s | Operating systems, complexity theory, computer architecture | 10 |
| 1990s | The web, parallel computing, formal verification | 11 |
| 2000s | Cryptography, object-oriented programming, networking | 10 |
| 2010s | Deep learning, distributed systems, quantum computing | 13 |
| 2020s | Reinforcement learning, high-performance computing | 6 |

## License

This book was generated with AI assistance and reflects the state of knowledge as of July 2026. Readers are encouraged to consult the primary sources cited in each chapter for authoritative details.
