# 数学 M1 · 第 1 课 · 概念 3「点积 / 内积」· 真跑（NumPy 验证）
# 要求：先手算再跑，对照；贴代码 + 输出。
#
# 1) 建 u、v（float）：u = (2, -1, 3)，v = (1, 4, -2)。
# 2) 分别用 np.dot(u, v)、u @ v、np.sum(u * v) 算内积，打印并和手算 uᵀv 对照。
# 3) 打印 u @ u，并和 np.linalg.norm(u) ** 2 对照（应等于 14）。
# 4) 线性回归式：w = np.array([0.5, -1, 2], dtype=float)，b = 0.1；
#    算 y_hat = w @ u + b，打印（应和手算 8.1 对上）。
# 5) 注释里答：np.dot(u, v) 与 u @ v 结果一样吗？u @ v 的结果是标量还是数组？
import numpy as np
u = np.array((2,-1,3),dtype=float)
v = np.array((1,4,-2),dtype=float)
print(np.dot(u,v))
print(u@v)
print(np.sum(u*v))
#np.linalg.norm(u) ** 2 没学过这个
w = np.array([0.5,-1,2],dtype=float)
b = 0.1
y_hat = w @ u+b
print(np.linalg.norm(u) **2)
print(u @ u)
print(y_hat)
#same,标量
