# 数学 M1 · 第 1 课 · 演示：NumPy 里怎么定义向量、怎么算点积
# 用法：直接运行，看输出；看完再照样子去填 ex_M1_01_3.py（换成题里的 u、v）
# 这里的演示数字是 a = (1, 2)，b = (3, 4)，不是题的答案。

import numpy as np

# ---------- 1) 定义向量： 变量名 = np.array([分量, 分量]) ----------
a = np.array([1, 2], dtype=float)   # 这就是向量 (1, 2)
b = np.array([3, 4], dtype=float)

print(a)         # [1. 2.]
print(a.shape)   # (2,)   → 1 维、2 个分量
print(a.dtype)   # float64 → 小数类型

# ---------- 2) 三种写法算点积：应都得 1*3 + 2*4 = 11 ----------
# 写法 A：函数式 np.dot(第一个向量, 第二个向量)
print(np.dot(a, b))      # 11.0

# 写法 B：运算符式 a @ b（和 np.dot 完全一样，只是短）
print(a @ b)             # 11.0

# 写法 C：拆成两步——先逐位乘（*），再求和
print(a * b)             # [3. 8.]  ← 逐位相乘，还是 2 个数的数组
print(np.sum(a * b))     # 11.0     ← 再把这 2 个数加起来

# ---------- 3) 自己点自己 = 长度的平方 ----------
print(a @ a)                   # 1*1 + 2*2 = 5.0
print(np.linalg.norm(a) ** 2)  # 5.000000000000001  ← 浮点误差，≈5（这就是要用 allclose 的原因）
print(np.allclose(a @ a, 5))   # True  ← 浮点比较用 allclose
