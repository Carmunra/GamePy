import unittest
from unittest.mock import patch
from models.calcular import Calcular


class TestCalcular(unittest.TestCase):
    def test_operations(self):
        for operation, expected in [(1, 11), (2, -3), (3, 28)]:
            with self.subTest(operation=operation), patch(
                "models.calcular.randint", side_effect=[4, 7, operation]
            ), patch("builtins.print"):
                question = Calcular(1)
                self.assertEqual(question.resultado, expected)
                self.assertTrue(question.checar_resultado(expected))
                self.assertFalse(question.checar_resultado(expected + 1))

    def test_levels(self):
        for level, maximum in enumerate([10, 100, 1000, 10000], 1):
            with self.subTest(level=level), patch(
                "models.calcular.randint", side_effect=[0, maximum, 1]
            ) as draw:
                Calcular(level)
                self.assertEqual([c.args for c in draw.call_args_list],
                                 [(0, maximum), (0, maximum), (1, 3)])
