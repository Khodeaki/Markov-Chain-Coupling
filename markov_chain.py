"""Listing 4: coupled two-state weather chain; fixed-time check added."""
import numpy as np
import matplotlib.pyplot as plt
from total_variation import RESULTS

T = np.array([[.9,.1],[.5,.5]])
PI = np.array([5/6,1/6])


def simulate_coupled_weather(n_simulations=10000, seed=None):
    rng = np.random.default_rng(seed)
    meeting_times, final_states_X = [], []
    for _ in range(n_simulations):
        X,Y,t = 0,1,0
        while X != Y:
            U = rng.random()
            if U < .5:
                X,Y = 0,0
            elif U < .9:
                X,Y = 0,1
            else:
                X,Y = 1,1
            t += 1
        meeting_times.append(t)
        final_states_X.append(X)
    return meeting_times, final_states_X


def simulate_fixed_time(n_simulations=10000, steps=20, seed=None):
    """Run both chains for a fixed horizon, including after coalescence."""
    rng = np.random.default_rng(seed)
    X = np.zeros(n_simulations,dtype=int)
    Y = np.ones(n_simulations,dtype=int)
    for _ in range(steps):
        U = rng.random(n_simulations)
        X = (U >= T[X,0]).astype(int)
        Y = (U >= T[Y,0]).astype(int)
    return np.bincount(X,minlength=2)/n_simulations, np.bincount(Y,minlength=2)/n_simulations


def plot_weather(meeting_times,final_states):
    mean = np.mean(meeting_times)
    probs = np.bincount(final_states,minlength=2)/len(final_states)
    fig,axes = plt.subplots(1,2,figsize=(12,5))
    x = np.arange(2)
    axes[0].bar(x-.175,probs,.35,label='Simulated meeting state')
    axes[0].bar(x+.175,PI,.35,label='Stationary distribution',alpha=.8)
    axes[0].set(title='Meeting-state vs stationary probabilities',ylabel='Probability',xticks=x,xticklabels=['Sunny','Rainy'])
    axes[0].legend()
    bins = np.arange(1,max(meeting_times)+2)-.5
    axes[1].hist(meeting_times,bins=bins,density=True,edgecolor='black',alpha=.75)
    axes[1].axvline(mean,linestyle='--',color='black',label=f'Mean: {mean:.2f}')
    axes[1].set(title='Histogram of meeting times',xlabel='Time steps',ylabel='Probability',xticks=range(1,max(meeting_times)+1))
    axes[1].legend()
    fig.tight_layout()
    return fig


if __name__ == '__main__':
    times,states = simulate_coupled_weather(seed=42)
    print(f'Mean meeting time: {np.mean(times):.4f} (theory: {1/.6:.4f})')
    print('Stationary distribution:',PI)
    print('Meeting-state distribution:',np.bincount(states,minlength=2)/len(states))
    print('Fixed-time marginals (20 steps):',simulate_fixed_time(seed=42))
    RESULTS.mkdir(exist_ok=True)
    plot_weather(times,states).savefig(RESULTS/'markov_chain.png',dpi=160)
    plt.close('all')
