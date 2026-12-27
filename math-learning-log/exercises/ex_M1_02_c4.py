# 数学 M1 · 第 2 课 · 概念 4「矩阵乘法」· 真跑（NumPy 验证）
# 用法：把题目写成代码，运行，贴代码 + 输出。
#
# 要建的数组（dtype=float）：
#   A = np.array([[1, 2, 3], [3, 2, 1]])     # 2x3
#   B = np.array([[0, 2], [1, -1], [0, 1]])  # 3x2
#   P = np.array([[1, 1], [0, 1]])
#   Q = np.array([[1, 0], [1, 1]])
#   R = np.array([[1, 0], [0, 0]])
#   S = np.array([[1, 1], [1, 1]])
#
# 1) print(A @ B); print((A @ B).shape); print(B @ A); print((B @ A).shape)
# 2) print(np.allclose((A @ B).T, B.T @ A.T))        # True
#    print((A.T @ B.T).shape)                        # (3, 3) 不是 2x2
# 3) print(P @ Q); print(Q @ P); print(P @ P)
# 4) print(P * Q)          # Hadamard：逐元素乘
# 5) print(R @ S); print(np.allclose(R @ S, (R @ S).T))   # False
#    print(np.allclose(R, R.T), np.allclose(S, S.T))     # True True
#
# 注释答：
# Q1: A @ B 的 shape 为什么是 (2, 2)？
# Q2: 为什么不能用 A * B 算矩阵乘积？（A * B 的形状为什么会报错？）
import numpy as np
A = np.array([[1, 2, 3], [3, 2, 1]], dtype=float)     # 2x3
B = np.array([[0, 2], [1, -1], [0, 1]],dtype=float)  # 3x2
P = np.array([[1, 1], [0, 1]],dtype=float)
Q = np.array([[1, 0], [1, 1]],dtype=float)
R = np.array([[1, 0], [0, 0]],dtype=float)
S = np.array([[1, 1], [1, 1]],dtype=float)
print(A @ B)
print((A @ B).shape)
print(B @ A)
print((B @ A).shape)
print(np.allclose((A @ B).T, B.T @ A.T))  
print((A.T @ B.T).shape)
print(P @ Q)
print(Q @ P); print(P @ P)
print(P * Q) 
print(R @ S)
print(np.allclose(R @ S, (R @ S).T)) 
print(np.allclose(R, R.T), np.allclose(S, S.T))
#因为根公式a(m,n)*b(n,p)=c(m,p); A*B是逐元素相乘再放回原位置，所以ab形状不同的情况下就会报错，而且不同意矩阵乘法的行乘列
try:
    print(A * B)             
except Exception as e:
    print(type(e).__name__, e)