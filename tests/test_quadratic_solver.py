import unittest

from quadratic_solver import solve_quadratic


class QuadraticSolverTests(unittest.TestCase):
    def test_two_real_roots(self):
        self.assertEqual(solve_quadratic(1, -5, 6), (3.0, 2.0))

    def test_repeated_root(self):
        self.assertEqual(solve_quadratic(1, -2, 1), 1.0)

    def test_complex_roots(self):
        solutions = solve_quadratic(1, 2, 2)
        self.assertEqual(solutions[0].real, -1.0)
        self.assertEqual(solutions[0].imag, 1.0)
        self.assertEqual(solutions[1].real, -1.0)
        self.assertEqual(solutions[1].imag, -1.0)


if __name__ == "__main__":
    unittest.main()
