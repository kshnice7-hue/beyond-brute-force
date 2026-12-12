# Beyond Brute Force: Following the Shape of Bitcoin

**Does Breaking Bitcoin Really Require a Quantum Computer?**
Exploratory mathematics research note, December 2026.
DOI: [10.5281/zenodo.25118935](https://doi.org/10.5281/zenodo.25118935)

This note asks whether a different mathematical representation could offer a
different way to think about Bitcoin's cryptographic search problem. It
transforms prime ranks and prime gaps into curves, compares them with the
real-valued form of the secp256k1 equation (y² = x³ + 7), and examines an
experimental three-region coordinate model (HPC-3) whose selected boundaries
coincide with dyadic halving ratios (1/128, 1/8, 7/8, 15/16).

## Main result, stated plainly

- Four selected boundaries coincide exactly with dyadic halving ratios, and a
  constructed real-curve mapping has zero equation residual. Both are
  arithmetic consequences of how the model was constructed.
- An independent approximation still has nonzero error: prime model RMSE
  3.5117% vs. natural-number control 3.5526% (normalized height, central
  20–80% interval). The control shows a similar optimum, so a prime-specific
  effect is **not** established.
- **No Bitcoin private-key recovery or predictive method has been
  demonstrated.** This is not an announcement of a Bitcoin breakthrough.

## Contents

- `article-en.html` — full article (English)
- `article-ko.html` — full article (Korean)
- `reproduce.py` — reproduction code (Python / NumPy)

## Reproduce

```sh
pip install numpy
python reproduce.py
```

Expected output includes the boundary ranks/primes
(9,255 → 96,017; 148,080 → 1,987,879; 1,036,560 → 16,090,673;
1,110,600 → 17,321,123; 1,184,640 → 18,558,361),
prime RMSE 3.5117%, natural RMSE 3.5526%, and the start-rank scan minima
(prime 0.7628%, natural 0.7911%).

## AI disclosure

The research questions and hypotheses were proposed by a human. ChatGPT
assisted with formulation, numerical calculations, figures, and critical
review. All numerical results can be checked independently with the code
above.

## Contact

elgnosis@proton.me

## License

Article text and figures: CC BY 4.0. Code: MIT.
