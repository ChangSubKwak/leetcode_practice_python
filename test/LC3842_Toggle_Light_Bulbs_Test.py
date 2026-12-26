import unittest
from main.LC3842_Toggle_Light_Bulbs import Solution

test = Solution()


class SolutionTest(unittest.TestCase):
    def test(self):
        self.assertEqual(test.toggleLightBulbs([10, 30, 20, 10]), [20, 30])

