# Split-Graph 2-Pebbling, Sharp $t$-Pebbling Bounds, and Graham's Conjecture

Manuscript and deterministic verification code for:

> **The 2-Pebbling Property, Sharp $t$-Pebbling Bounds, and Graham's Conjecture for Split Graphs**  
> Lluis Eriksson ([ORCID: 0009-0006-7494-9040](https://orcid.org/0009-0006-7494-9040))

## Main Results (`v1.0.2`)
1. **Theorem 1.1 (Full 2-Pebbling Property):** Every connected split graph satisfies Chung's $2$-pebbling property (`2PP`) and hence the odd $2$-pebbling property (`O2PP`). No split graph is a Lemke graph.
2. **Theorem 1.2 (Sharp $t$-Pebbling Bound):** For every connected split graph $G$ and $t \ge 1$, $\pi_t(G) \le \pi(G) + 2^{\operatorname{diam}(G)}(t-1)$, tight across all diameters $d \in \{0,1,2,3\}$ in both non-Class-0 ($\delta=1$, $\pi_t = n + 8t - 4$) and Class-0 ($\delta=3$, $\pi_t(G_8) = 8t$) families, while $G_{4,4}$ shows $\pi_1(G_{4,4}) = 10$ and $\pi_t(G_{4,4}) = 8t < \pi_1(G_{4,4}) + 8(t-1)$ for all $t \ge 2$.
3. **Theorem 1.3 (Graham's Conjecture):** $\pi(G \square H) \le \pi(G)\pi(H)$ holds whenever $G$ is a connected split graph and $H$ is any tree, complete graph, hypercube $Q_d$, complete bipartite graph, or complete multipartite graph, backed by an unconditional `O2PP` Cube Lifting Lemma bypassing strict product drops such as $\pi((K_3 + \text{leaf}) \square K_2) = 9 < 10$.

## Repository Structure
- `paper/main.tex`, `paper/references.bib`, `paper/figures/*.pdf` — `amsart` manuscript (CC-BY-4.0)
- `code/verify_split_pebbling.py` — Deterministic exact verification across all 164 connected split graphs ($n \le 7$), MILP/DP cross-checks of the Intra-Clique Move Elimination Lemma ($n=6$), extremal families ($d \in \{0,1,2,3\}$), $G_8$, $G_{4,4}$, and $(K_3+\text{leaf}) \square K_2$
- `code/generate_figures.py` — Vector PDF figure generator
- `tests/test_split_pebbling.py` — Pytest suite

## Reproducibility
```bash
pip install networkx pulp matplotlib numpy pytest
python code/verify_split_pebbling.py
pytest -v tests/test_split_pebbling.py
python code/generate_figures.py
cd paper && pdflatex main && bibtex main && pdflatex main && pdflatex main
```

## Licenses
- Manuscript (`paper/`): CC-BY-4.0
- Code (`code/`, `tests/`): MIT (`LICENSE`)
