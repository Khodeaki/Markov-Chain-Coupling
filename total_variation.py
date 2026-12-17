"""Listing 1: total variation distance and probability-mass visualization."""
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt

P = [0.1, 0.2, 0.3, 0.4]
Q = [0.4, 0.3, 0.2, 0.1]
RESULTS = Path(__file__).resolve().parents[1] / 'results'


def probability_vectors(p, q):
    p, q = np.asarray(p, dtype=float), np.asarray(q, dtype=float)
    if (p.ndim != 1 or p.shape != q.shape or not p.size or
            not np.all(np.isfinite(p)) or not np.all(np.isfinite(q)) or
            np.any(p < 0) or np.any(q < 0) or
            not np.isclose(p.sum(), 1) or not np.isclose(q.sum(), 1)):
        raise ValueError('Expected two valid probability vectors of equal length.')
    return p / p.sum(), q / q.sum()


def calculate_tv_distance(p, q):
    p, q = probability_vectors(p, q)
    positive_excess = p[p > q] - q[p > q]
    return np.sum(positive_excess)


def plot_tv_distance(p, q):
    p, q = probability_vectors(p, q)
    states = np.arange(1, len(p) + 1)
    fig, ax = plt.subplots(figsize=(8, 5))
    ax.bar(states - .15, p, width=.3, label='Distribution p', color='navy', edgecolor='black')
    ax.bar(states + .15, q, width=.3, label='Distribution q', color='teal', edgecolor='black')
    excess = p > q
    ax.bar(states[excess] - .15, (p-q)[excess], width=.3, bottom=q[excess],
           color='gold', hatch='//', edgecolor='black', label='TV difference (excess)')
    ax.set(title=f'Total Variation Distance (TVD = {calculate_tv_distance(p,q):.2f})',
           xlabel='Sample space', ylabel='Probability', xticks=states)
    ax.legend(); ax.grid(axis='y', linestyle='--', alpha=.5)
    fig.tight_layout()
    return fig


if __name__ == '__main__':
    print(f'Calculated Total Variation Distance: {calculate_tv_distance(P,Q):.6f}')
    RESULTS.mkdir(exist_ok=True)
    plot_tv_distance(P,Q).savefig(RESULTS / 'total_variation.png', dpi=160)
    plt.close('all')
