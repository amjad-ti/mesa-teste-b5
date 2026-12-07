import unittest

from calc import media, soma, subtrair


class TestCalc(unittest.TestCase):
    def test_soma(self):
        self.assertEqual(soma(2, 3), 5)
        self.assertEqual(soma(-1, 1), 0)

    def test_media(self):
        self.assertEqual(media([1, 2, 3]), 2)
        self.assertAlmostEqual(media([1, 2]), 1.5)

    def test_subtrair(self):
        self.assertEqual(subtrair(5, 3), 2)
        self.assertEqual(subtrair(3, 5), -2)
        self.assertEqual(subtrair(0, 0), 0)


if __name__ == '__main__':
    unittest.main()
