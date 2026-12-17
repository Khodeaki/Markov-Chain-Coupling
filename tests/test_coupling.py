import sys
import unittest
from pathlib import Path
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'src'))
from total_variation import P,Q,calculate_tv_distance
from optimal_coupling import sample_from_optimal_coupling
from markov_chain import T,PI,simulate_coupled_weather,simulate_fixed_time

class CouplingTests(unittest.TestCase):
    def test_tvd(self):
        self.assertAlmostEqual(calculate_tv_distance(P,Q),.4)
        self.assertAlmostEqual(calculate_tv_distance(P,P),0)
        self.assertAlmostEqual(calculate_tv_distance([1,0],[0,1]),1)

    def test_marginals_and_mismatch(self):
        X,Y = sample_from_optimal_coupling(P,Q,10000,seed=42)
        for samples,target in ((X,P),(Y,Q)):
            np.testing.assert_allclose(np.bincount(samples,minlength=5)[1:]/len(samples),target,atol=.025)
        self.assertAlmostEqual(np.mean(X!=Y),.4,delta=.025)

    def test_boundary_cases(self):
        X,Y = sample_from_optimal_coupling(P,P,100,seed=42)
        self.assertTrue(np.all(X==Y))
        X,Y = sample_from_optimal_coupling([1,0],[0,1],100,seed=42)
        self.assertTrue(np.all(X!=Y))

    def test_markov(self):
        np.testing.assert_allclose(PI@T,PI)
        times,_ = simulate_coupled_weather(seed=42)
        self.assertAlmostEqual(np.mean(times),1/.6,delta=.05)
        X,Y = simulate_fixed_time(seed=42)
        np.testing.assert_allclose(X,PI,atol=.025)
        np.testing.assert_allclose(Y,PI,atol=.025)

if __name__ == '__main__': unittest.main()
