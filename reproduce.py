"""Reproduce the arithmetic and a simple geometric control experiment.
Not a key recovery method; no Bitcoin keys are used.
Requires numpy. Rank starts at 1 (2 is the first prime).
"""
import numpy as np
from pathlib import Path
from tempfile import TemporaryDirectory

export_dir = TemporaryDirectory()
output = Path(export_dir.name)
N = 1_184_640
limit = 19_000_000
sieve = np.ones(limit + 1, dtype=bool)
sieve[:2] = False
for i in range(2, int(limit ** .5) + 1):
    if sieve[i]:
        sieve[i * i::i] = False
primes = np.flatnonzero(sieve)[:N]
assert len(primes) == N
ranks = [N // 128, N // 8, 7 * N // 8, 15 * N // 16, N]
for k in ranks:
    print(f'{k:>10,} {primes[k - 1]:>12,} {100 * k / N:.8f}%')

# Fixed A end, compare normalized reciprocal curve to real elliptic curve.
u = np.linspace(.2, .8, 4001)
E = (np.sqrt(27 * u ** 3 + 7) - np.sqrt(7)) / (np.sqrt(34) - np.sqrt(7))
k = np.arange(ranks[0], ranks[1] + 1, dtype=float)
for name, seq in [('prime', primes[k.astype(int) - 1]), ('natural', k)]:
    x = np.log(seq[-1] / seq) / np.log(seq[-1] / seq[0])
    y = (1 / k - 1 / k[-1]) / (1 / k[0] - 1 / k[-1])
    pred = np.interp(u, x[::-1], y[::-1])
    print(name, 'RMSE (%)', 100 * np.sqrt(np.mean((pred - E) ** 2)))
    np.savez(output / ('shape_' + name + '.npz'), u=u, pred=pred, E=E)

b = ranks[1]
lp = np.log(primes[:b])

def error(a, seqlog=lp):
    target = seqlog[-1] - u * (seqlog[-1] - seqlog[a - 1])
    idx = np.searchsorted(seqlog, target, side='left')
    idx = np.clip(idx, 1, len(seqlog) - 1)
    ylo = (1 / idx - 1 / b) / (1 / a - 1 / b)
    yhi = (1 / (idx + 1) - 1 / b) / (1 / a - 1 / b)
    w = (target - seqlog[idx - 1]) / (seqlog[idx] - seqlog[idx - 1])
    return 100 * np.sqrt(np.mean((ylo + (yhi - ylo) * w - E) ** 2))

for name, logs in [('prime', lp), ('natural', np.log(np.arange(1, b + 1, dtype=float)))]:
    cand = np.arange(int(.005 * N), int(.012 * N) + 1)
    vals = np.array([error(a, logs) for a in cand])
    i = vals.argmin()
    print(name, 'scan best', cand[i], 100 * cand[i] / N, vals[i],
          'target error', error(ranks[0], logs))
    np.savez(output / ('scan_' + name + '.npz'), rank=cand,
             pct=100 * cand / N, rmse=vals)
