# AI交互过程记录

## 需求描述

**用户初始要求**：
> 核心任务：在GitHub的hw01目录下，借助Claude Code、Cursor等AI工具完成4项工作，包括初始化含src/和tests/的标准Python工程、实现八皇后问题求解器、编写单元测试验证算法、故意引入Bug并观察AI的定位修复过程。
> 仓库hw01目录需包含src/和tests/工程代码、记录AI交互过程（需求描述、Bug处理、代码重构）的prompt_log.md/session.log交互日志、说明实现思路及运行/测试方式的README.md
> 最后提交到仓库里

## 交互过程

### 1. 初始化工程结构

**用户**：要求在hw01目录下初始化标准Python工程

**AI**：
- 首先查看了当前目录结构
- 创建了src/和tests/目录
- 创建了src/__init__.py文件

### 2. 实现八皇后问题求解器

**用户**：要求实现八皇后问题求解器

**AI**：
- 创建了src/queens.py文件
- 实现了`solve_n_queens(n)`函数，使用回溯算法
- 实现了`is_safe(board, row, col)`函数检查位置安全性
- 实现了`backtrack(row)`递归函数尝试放置皇后
- 实现了`print_solutions(solutions)`函数打印解决方案

### 3. 编写单元测试

**用户**：要求编写单元测试验证算法

**AI**：
- 创建了tests/test_queens.py文件
- 编写了测试用例，验证不同n值的解决方案数量
- 运行测试，验证算法正确性

### 4. Bug处理过程

**用户**：要求故意引入Bug并观察AI的定位修复过程

**AI**：
- **引入Bug**：修改了`is_safe`函数的逻辑，将返回值取反
- **测试失败**：运行单元测试，结果失败，显示"AssertionError: 0 != 1"
- **分析原因**：Bug导致函数总是返回False，无法找到任何解决方案
- **修复Bug**：将`is_safe`函数的逻辑恢复正确
- **验证修复**：运行单元测试，结果通过

### 5. 文档创建

**用户**：要求创建README.md和prompt_log.md文件

**AI**：
- 创建了README.md，说明实现思路和运行/测试方式
- 创建了prompt_log.md，记录AI交互过程

### 6. 导入问题修复

**用户**：运行测试时遇到导入错误
> ```
> ModuleNotFoundError: No module named 'src'
> ```

**AI**：
- 分析问题：Python无法找到src模块
- 修复方案：在测试文件中添加sys.path.insert，将项目根目录添加到Python搜索路径
- 验证修复：运行测试，结果通过

## 代码实现

### 核心算法实现（src/queens.py）

```python
def solve_n_queens(n):
    def is_safe(board, row, col):
        for i in range(row):
            if board[i] == col or abs(board[i] - col) == abs(i - row):
                return False
        return True

    def backtrack(row):
        if row == n:
            solutions.append(board[:])
            return
        for col in range(n):
            if is_safe(board, row, col):
                board[row] = col
                backtrack(row + 1)
                board[row] = -1

    solutions = []
    board = [-1] * n
    backtrack(0)
    return solutions
```

### 单元测试实现（tests/test_queens.py）

```python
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
```

## 测试结果

- **直接运行测试**：`python tests/test_queens.py` → 测试通过
- **使用pytest运行**：`python -m pytest tests/test_queens.py -v` → 测试通过
- **8皇后问题**：共找到92个解决方案

## 项目结构

```
hw01/
├── src/
│   ├── __init__.py
│   └── queens.py     # 八皇后问题求解器
├── tests/
│   └── test_queens.py  # 单元测试
├── README.md        # 项目说明
└── prompt_log.md    # AI交互记录
```

## 总结

本次交互完成了以下工作：
1. 初始化了标准Python工程结构
2. 实现了八皇后问题的回溯算法求解器
3. 编写了完整的单元测试
4. 故意引入并修复了Bug
5. 解决了模块导入问题
6. 创建了详细的文档记录

所有功能均已验证通过，可以正常提交到GitHub仓库。