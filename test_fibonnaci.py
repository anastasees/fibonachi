import unittest
from fibonacci import fibonacci

class TestFibonacci(unittest.TestCase):
    
    def test_known_values(self):
        self.assertEqual(fibonacci(0), 0)
        self.assertEqual(fibonacci(1), 1)
        self.assertEqual(fibonacci(2), 1)
        self.assertEqual(fibonacci(3), 2)
        self.assertEqual(fibonacci(6), 8)
        self.assertEqual(fibonacci(10), 55)
        self.assertEqual(fibonacci(15), 610)

    def test_negative_input(self):
        with self.assertRaises(ValueError) as context:
            fibonacci(-5)
        self.assertIn("не може бути від'ємним", str(context.exception))

    def test_non_integer_input(self):
        with self.assertRaises(TypeError) as context:
            fibonacci(3.14)
        self.assertIn("повинен бути цілим числом", str(context.exception))
        
        with self.assertRaises(TypeError):
            fibonacci("hello")

if __name__ == '__main__':
    unittest.main()