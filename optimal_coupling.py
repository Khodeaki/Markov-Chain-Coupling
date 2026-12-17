"""Listing 2: maximal coupling and Monte Carlo marginal verification."""
import numpy as np
import matplotlib.pyplot as plt
from total_variation import P, Q, RESULTS, probability_vectors, calculate_tv_distance


def sample_from_optimal_coupling(p, q, n_samples, seed=None):
    p, q = probability_vectors(p, q)
    if not isinstance(n_samples, (int, np.integer)) or n_samples < 1:
        raise ValueError('n_samples must be a positive integer.')
    rng = np.random.default_rng(seed)
    states = np.arange(1, len(p)+1)
    min_pq = np.minimum(p,q)
    C = float(min_pq.sum())
    X = np.zeros(n_samples, dtype=int)
    Y = np.zeros(n_samples, dtype=int)
    # Only normalize a component when it has positive mass.
    if np.array_equal(p,q):
        X = rng.choice(states, size=n_samples, p=p)
        return X, X.copy()
    p_rem, q_rem = p-min_pq, q-min_pq
    matched = rng.random(n_samples) < C
    if matched.any():
        X[matched] = rng.choice(states, size=matched.sum(), p=min_pq/C)
        Y[matched] = X[matched]
    if (~matched).any():
        X[~matched] = rng.choice(states, size=(~matched).sum(), p=p_rem/p_rem.sum())
        Y[~matched] = rng.choice(states, size=(~matched).sum(), p=q_rem/q_rem.sum())
    return X,Y


def plot_marginals(p, q, X, Y):
    states = np.arange(1,len(p)+1)
    fig, axes = plt.subplots(1,2,figsize=(11,4.5))
    for ax, target, samples, name in zip(axes, (p,q), (X,Y), ('X','Y')):
        empirical = np.bincount(samples, minlength=len(states)+1)[1:] / len(samples)
        ax.bar(states-.2,target,.4,label='Theoretical')
        ax.bar(states+.2,empirical,.4,label='Empirical')
        ax.set(title=f'Marginal preservation: {name}', xlabel='State', ylabel='Probability', xticks=states)
        ax.legend()
    fig.tight_layout()
    return fig


if __name__ == '__main__':
    X,Y = sample_from_optimal_coupling(P,Q,10000,seed=42)
    print(f'Theoretical TV Distance: {calculate_tv_distance(P,Q):.4f}')
    print(f'Empirical P(X != Y): {np.mean(X != Y):.4f}')
    RESULTS.mkdir(exist_ok=True)
    plot_marginals(P,Q,X,Y).savefig(RESULTS/'marginals.png',dpi=160)
    plt.close('all')
