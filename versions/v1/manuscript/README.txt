Minimum sweeps and the width endpoints in Boldi and Vigna's question

Build with Tectonic 0.17.0 using tectonic note.tex or run pdflatex note.tex twice.
The bibliography is included. The article uses Latin Modern, AMS, booktabs, array, geometry, hyperref and xurl.

Run python3 verify.py with Python 3.9 or later and assertions enabled.
For every naturally labelled poset on 0 to 5 points the program enumerates all orders and all subsets of requirements they meet, then compares that collection with all chains of the two-layer product. Separately, it computes the exact set-cover minimum for convex-set separations and compares it with both maxima in Theorem 1 and the equality cases in Corollary 2 where applicable.
Expected counts by size are 1, 1, 2, 7, 40 and 357.
The article gives the general proofs. Formal coverage identifies the Lean statements and their domains.

Copyright 2026 Haobo Ma and Wenlin Zhang. CC BY 4.0
https://creativecommons.org/licenses/by/4.0/
