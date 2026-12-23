# Ramsey lower bounds for small 5-chromatic graphs, and R(G) ≥ 29 for every graph with χ(G) = 5

Fernando Moreno Ruiz, 23 December 2026. Paper: `paper.tex` and `paper.pdf`.

## Context

R(G) is the diagonal Ramsey number of G, with copies that need not be induced. Erdős Problem #87 asks how small R(G) can be among graphs with χ(G) = k, compared with R(k) = R(K_k). Faudree and McKay showed R(W₆) = 17 < 18 = R(4), with χ(W₆) = 4. For k = 5, 43 ≤ R(5) ≤ 46.

The Erdős Problem a Day working report (https://erdosproblemaday.com/report/87) gives two results:
- R(K₂ ∨ C₅) ≥ 26;
- a reduction: f(k) = min{R(G) : χ(G) = k} ≥ T follows from checking the connected k-critical graphs with at most ⌈(T−1)/(k−1)⌉ vertices. It is the Chvátal–Harary bound R(G,H) ≥ (χ(G)−1)(c(H)−1)+1 (Pacific J. Math. 41 (1972); DS1 §5.18(a)) applied to a minimal critical subgraph.

With T = 26 these already give f(5) ≥ 26 (s = 7, and the only graphs to check are K₅ and K₂ ∨ C₅). Our improvement is from 26 to 29.

## Results

- **(a)** R(K₂ ∨ C₅) ≥ 38, where K₂ ∨ C₅ = K₇ − C₅. The certificate is the Paley graph P₃₇, which is self-complementary and K₅-free.
- **(b)** R(K₁ ∨ X₁₂) ≥ 34, where X₁₂ is the 4-critical graph on 7 vertices with 12 edges. The certificate is the circulant on Z₃₃ with S = ±{1, 3, 8, 10, 11, 12, 14}.
- **(c)** f(5) ≥ 29: every graph G with χ(G) = 5 has R(G) ≥ 29.
  - By the reduction with T = 29, only the connected 5-critical graphs on at most 7 vertices matter.
  - These are exactly K₅ and K₂ ∨ C₅, by an exhaustive enumeration of our own, which agrees with McKay's catalogue.
  - Both have R ≥ 38 by (a).
- **(d)** R(H₈ₐ) ≥ f(5) ≥ min(R(H₈ₐ), 33), where H₈ₐ = K₁ ∨ M and M is the Moser spindle.
  - Our exhaustive enumeration (`code/crit_enum.c`) shows that the connected 5-critical graphs on 8 vertices are exactly H₈ₐ and H₈ᵦ = K₁ ∨ X₁₂ (5040 and 6720 labelled copies, checked orbit by orbit). This agrees with McKay's catalogue and with the referee's enumeration, but uses neither.
  - For T ≤ 33 we have s ≤ 8, and every other graph in the list has R ≥ 34.
  - In particular, f(5) = R(H₈ₐ) if R(H₈ₐ) ≤ 33.

**What blocks 30.**
- By (d), f(5) ≥ 30 if and only if R(H₈ₐ) ≥ 30.
- For H₈ₐ only R ≥ 29 is known, from the Turán-type colouring 4·K₇.
- So f(5) ≥ 30 needs a 2-colouring of K₂₉ with no monochromatic K₁ ∨ M. No circulant colouring on 29 to 36 vertices gives one.
- If R(H₈ₐ) = 29, then f(5) = 29 < 43 ≤ R(5), a 5-chromatic analogue of W₆. We have no upper bound on R(H₈ₐ).

These are lower bounds for specific graphs and for the minimum at k = 5. They do not resolve either asymptotic question of Problem #87.

**Prior work.**
- Radziszowski's survey DS1 (revision 18, April 2026) defines W_{2,5} = K₂ + C₅ but gives no diagonal value or bound for it.
- The bound inherited from K₅ − e ⊆ K₂ ∨ C₅ is 22, and the EPD report raised it to 26.
- Lin, Li and Shen (Eur. J. Combin. 40 (2014) 65–72) prove, according to the abstract (we have not seen the full text), that R(K₁ + G) ≥ 2q + 1 when q ≡ 1 (mod 4) is a prime power, δ(G) ≥ 1 and the Paley graph P_q contains no G. Here K₂ ∨ C₅ = K₁ + W₆.
  - P_q contains W₆ iff the neighbourhood of 0 contains a 5-cycle.
  - `code/paley_w6.py` builds GF(q) from a primitive polynomial for all 438 prime powers q ≡ 1 (mod 4), q ≤ 6400, and also q = 5⁷. Only P₅, P₉ and P₁₃ are W₆-free.
  - For q > 6400 = 5²·2⁸, P_q is 5-existentially closed (Bollobás–Thomason 1981, as stated by Cameron–Stark, Electron. J. Combin. 9 (2002) #R31; we have not seen the original). So it contains every 6-vertex graph.
  - Independently of that constant, `code/paley_w6.c` finds W₆ in P_q for all 6904 primes q ≡ 1 (mod 4) with 17 ≤ q ≤ 150 000.
  - So that theorem gives at most R(K₂ ∨ C₅) ≥ 27, via P₁₃; our 38 improves it.
- DS1 §3.1(f) records that Wang and Li (Discrete Appl. Math. 160 (2012) 2063–2068) generalize the Paley bound for K_k − e to K_k − F for some small F. We have not seen that paper; if its statement has the same form with F = C₅, the condition is again that P_p contains no K₆ − C₅ = W₆, so it also gives at most 27.
- We found nothing else. That is a failed search, not a proof of novelty.

## What is proof and what is computation

- **By hand.**
  - Lemma 2: critical graphs are connected and have minimum degree ≥ k−1.
  - Lemma 3: the reduction, with proof.
  - The correctness of the structural tests: G ⊇ K₂ ∨ C₅ iff some edge has a 5-cycle in its common neighbourhood, and G ⊇ K₁ ∨ X iff some vertex has X in its neighbourhood.
  - (a) itself: the affine maps x ↦ ax + b with a a nonzero square act transitively on the edges of P₃₇ (−1 is a square mod 37), and the common neighbourhood of the edge 01, {4, 10, 11, 12, 26, 27, 28, 34}, induces a bipartite graph with parts {4, 10, 12, 27} and {11, 26, 28, 34}, so it has no 5-cycle. x ↦ 2x maps P₃₇ to its complement.
- **Exact computation (`code/critical.py`).**
  - It enumerates all labelled graphs on 5, 6 and 7 vertices whose complement has maximum degree ≤ n − 5: 1, 76 and 15 796 graphs.
  - The connected 5-critical ones are K₅ (1 labelling), none on 6 vertices, and K₂ ∨ C₅ (all 252 labellings).
  - It also checks McKay's files crit_5_5, crit_7_5 and crit_8_5: the SHA-256 hashes match those pinned in the EPD report, and every graph in them is connected and 5-critical.
- **Exact computation (`code/crit_enum.c`).**
  - The same enumeration in C for n ≤ 8: 1, 76, 15 796 and 5 651 384 labelled complements, giving 1, 0, 252 and 11 760 connected 5-critical graphs.
  - On 8 vertices, the 11 760 are exactly the labelled copies of H₈ₐ (5040) and H₈ᵦ (6720).
  - Control k = 4: K₄; nothing on 5 vertices; W₆ (72 copies); on 7 vertices exactly the Moser spindle (630) and X₁₂ (840).
- **Exact computation (`code/paley_w6.py`, `code/paley_w6.c`).** The Paley check above. It is used only for the comparison with Lin–Li–Shen.
- **Certificate checks (`code/certificates.py`).**
  - Each witness is tested with a generic backtracking subgraph search, plus a structurally different test: the common-neighbourhood 5-cycle test for K₂ ∨ C₅ and the apex test for K₁ ∨ X.
  - Controls with planted copies must be detected, and they are.
  - The EPD 25-vertex colouring is re-checked.
- **Evidence only (`code/circ_apex.c`).** It runs an exhaustive search over circulant colourings, the table in Section 5 of the paper. It is not needed for (a)–(c).

Nothing depends on the completeness of McKay's catalogue: our enumeration covers n ≤ 8. The only external input beyond the cited lemmas is the Bollobás–Thomason constant, and it is used only in the comparison with Lin–Li–Shen.

## Files

| File | Content |
|---|---|
| `witnesses/paley37.g6` | red graph of the colouring for (a); blue = complement |
| `witnesses/circulant33.g6` | red graph of the colouring for (b) |
| `witnesses/turan28.g6` | red graph 4·K₇ (R(H₈ₐ), R(H₈ᵦ) ≥ 29) |
| `witnesses/epd25.g6` | the 25-vertex certificate of the EPD report |
| `witnesses/patterns.g6` | K₅, K₂ ∨ C₅, H₈ₐ, H₈ᵦ |
| `data/crit_{5,7,8}_5.g6` | McKay's edge-critical graph files (generated by O. Lalonde's gencrit), unchanged |
| `code/` | our programs: `graphs.py`, `subgraph.py`, `critical.py`, `certificates.py`, `crit_enum.c`, `paley_w6.py`, `paley_w6.c`, `circ_apex.c` |
| `logs/` | expected outputs |
| `referee/` | the referee's independent programs and logs (see `referee/README.md`) |

## Reproducing

```
./run_checks.sh          # python3 (standard library); cc optional for the C programs
FULL=1 ./run_checks.sh   # also the Paley scan up to 150 000 instead of 1000
```

The script writes to `out/` and compares every log with `logs/`.

## Licence

See `LICENSE`: CC BY 4.0 for the text, MIT for the code. The files in `data/` are McKay's and are included unchanged for reproducibility.
