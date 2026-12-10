import unittest

class firstTest(unittest.TestCase):
    def test_sum(self):
        sum = 1 + 1
        self.assertEqual(2, sum)

    def test_sum_fail(self):
        sum = 1+1
        self.assertNotEqual(1,sum)


if "__name__" == "__main__":
    main()


