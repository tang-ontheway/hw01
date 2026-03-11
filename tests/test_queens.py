import unittest
import sys
import os

# 添加项目根目录到Python搜索路径
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.queens import solve_n_queens

class TestQueens(unittest.TestCase):
    def test_n_queens(self):
        # 测试基本情况
        self.assertEqual(len(solve_n_queens(1)), 1)
        self.assertEqual(len(solve_n_queens(2)), 0)
        self.assertEqual(len(solve_n_queens(3)), 0)
        self.assertEqual(len(solve_n_queens(4)), 2)
        # 测试8皇后
        self.assertEqual(len(solve_n_queens(8)), 92)

if __name__ == '__main__':
    unittest.main()