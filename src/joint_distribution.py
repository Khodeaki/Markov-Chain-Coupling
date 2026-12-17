"""Listing 3: empirical joint distribution of the maximal coupling."""
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from total_variation import P,Q,RESULTS
from optimal_coupling import sample_from_optimal_coupling


def plot_joint_distribution(X,Y,n_states):
    states = np.arange(1,n_states+1)
    edges = np.arange(.5,n_states+1.5,1)
    counts,_,_ = np.histogram2d(X,Y,bins=edges)
    joint_prob = counts / len(X)
    fig,ax = plt.subplots(figsize=(7,6))
    sns.heatmap(joint_prob,annot=True,fmt='.4f',cmap='YlGnBu',
                xticklabels=states,yticklabels=states,cbar=False,ax=ax)
    ax.set(title='Empirical joint distribution s(x,y)',xlabel='Value of Y (q)',ylabel='Value of X (p)')
    fig.tight_layout()
    return fig


if __name__ == '__main__':
    X,Y = sample_from_optimal_coupling(P,Q,10000,seed=42)
    RESULTS.mkdir(exist_ok=True)
    plot_joint_distribution(X,Y,len(P)).savefig(RESULTS/'joint_distribution.png',dpi=160)
    plt.close('all')
