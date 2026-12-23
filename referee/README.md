# Referee's independent programs

The referee wrote these programs before reading the code in `../code/`, and used them to check Theorem 1(a)–(c) of the paper. Only the comments have been translated into English. The code and its output strings are unchanged, so some output is in Spanish; each program's header comment gives a glossary. The logs in `logs/` are the referee's own runs.

The referee's code for K₂ ∨ C₅ is ours, `F~vNG`. Its codes for H₈ₐ and H₈ᵦ, `G~rLc[` and `G~zTc[`, differ from ours (`GQjRv{`, `GEnbv{`) only by the labelling: `logs/checks1.txt` shows that each of ours contains the referee's graph with the same number of vertices and edges.

| File | What it does | Log |
|---|---|---|
| `sub.c` | Generic non-induced subgraph test by backtracking, in a graph and in its complement, with an optional planted copy as a control. | `logs/checks1.txt`: P₃₇ avoids K₂ ∨ C₅ and K₅ in both colours; the circulant on Z₃₃ avoids H₈ᵦ; the EPD 25-vertex colouring avoids K₂ ∨ C₅; planted copies are found. |
| `crit.c` | Enumerates the labelled connected k-critical graphs on n vertices through their complements of maximum degree ≤ n − k, and groups them into isomorphism classes. | `logs/crit8_5.txt`: for n = 8 and k = 5, 5 651 384 complements give 11 760 critical graphs in exactly two classes, 5040 + 6720 labellings with \|Aut\| = 8 and 6. |
| `circ.c` | Exhaustive search over the circulant colourings of K_N using the generic test of `sub.c`. This method differs from the apex test of `../code/circ_apex.c`. | `logs/circ_K2C5.txt`, `logs/circ_H8a.txt` (N = 30–36), `logs/circ_H8b.txt`, `logs/circ_time.txt`. They agree with the table in Section 5 of the paper on the values of N they cover. |
| `gen.py` | Writes the graph6 codes of P₃₇, the circulant on Z₃₃, K₂ ∨ C₅ and K₅. | `logs/patterns.txt` |
| `plant.py` | Plants a random copy of a pattern in a host graph (a control). | — |
| `r55.sh` | Checks whether McKay's known (5,5,42)-graphs avoid K₂ ∨ C₅ in both colours. McKay's data file is not included. | `logs/r55.txt`: none of the 328 graphs avoids it. |

Earlier, the referee also ran `crit.c` with n ≤ 8 and k = 4 as a control. It found K₄, nothing on 5 vertices, W₆ (72 labellings), and two classes on 7 vertices. `../code/crit_enum.c` gives the same counts.

## Reproducing

```
cc -O2 -o crit crit.c && ./crit 8 5                  # compare with logs/crit8_5.txt (a few seconds)
cc -O2 -o circ circ.c && ./circ 'F~vNG' 25 40        # compare with logs/circ_K2C5.txt (a few minutes)
cc -O2 -o sub sub.c && ./sub "$(python3 gen.py | awk '/paley37/{print $2}')" 'F~vNG'
```

`../run_checks.sh` runs `crit 8 5` and compares its output with `logs/crit8_5.txt`.
