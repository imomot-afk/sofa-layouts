import unittest
from bedroom import measure

class BedroomTest(unittest.TestCase):
    def test_project(self):
        self.assertEqual(measure(2690,2680,1920,350,200,70),(10,380,280,480))
    def test_overlap(self):
        self.assertEqual(measure(2650,2680,1920,350,280,70),(-30,380,280,560))
    def test_invalid(self):
        for v in (-1,200,370):
            with self.assertRaises(ValueError):
                measure(2690,2680,1920,350,200,v)

if __name__ == "__main__":
    unittest.main()
