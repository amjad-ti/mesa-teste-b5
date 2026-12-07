import unittest

from calc import media, soma


class TestCalc(unittest.TestCase):
    def test_soma(self):
        self.assertEqual(soma(2, 3), 5)

    def test_media_normal(self):
        self.assertEqual(media([1, 2, 3, 4]), 2.5)

    def test_media_vazia(self):
        self.assertEqual(media([]), 0)


if __name__ == "__main__":
    unittest.main()
