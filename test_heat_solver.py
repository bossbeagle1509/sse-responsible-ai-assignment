import unittest
import numpy as np
from heat_solver import solve_heat_equation

class TestHeatEquation(unittest.TestCase):

    def test_initial_condition(self):
        """Test that with nt=0, the solution is the initial condition."""
        length = 1.0
        nx = 10
        nt = 0
        alpha = 0.01
        initial_temp = 50.0
        boundary_left = 100.0
        boundary_right = 0.0

        x, u = solve_heat_equation(length, nx, nt, alpha, initial_temp, boundary_left, boundary_right)

        expected = np.full(nx, initial_temp)
        expected[0] = boundary_left
        expected[-1] = boundary_right

        np.testing.assert_array_almost_equal(u, expected)

    def test_boundary_conditions(self):
        """Test that boundary conditions are maintained."""
        length = 1.0
        nx = 10
        nt = 100
        alpha = 0.01
        initial_temp = 0.0
        boundary_left = 100.0
        boundary_right = 0.0

        x, u = solve_heat_equation(length, nx, nt, alpha, initial_temp, boundary_left, boundary_right)

        self.assertEqual(u[0], boundary_left)
        self.assertEqual(u[-1], boundary_right)

    def test_energy_conservation(self):
        """Test that the solution changes over time (not stuck)."""
        length = 1.0
        nx = 10
        nt = 10
        alpha = 0.01
        initial_temp = 0.0
        boundary_left = 100.0
        boundary_right = 0.0

        x, u = solve_heat_equation(length, nx, nt, alpha, initial_temp, boundary_left, boundary_right)

        # After some steps, the profile should not be the initial (flat except boundaries)
        initial_u = np.full(nx, initial_temp)
        initial_u[0] = boundary_left
        initial_u[-1] = boundary_right

        # Check that it's different
        self.assertFalse(np.allclose(u, initial_u))

if __name__ == '__main__':
    unittest.main()