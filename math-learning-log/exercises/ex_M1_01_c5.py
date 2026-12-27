# 数学 M1 · 第 1 课 · 概念 5「正交、正交向量」· 真跑（NumPy 验证）
# 用法：把注释换/补成代码，运行，贴代码 + 输出。
#
# 1) a = (1, 2)、b = (2, -1)（float）：print(a @ b)（应 0.0）
#    print(np.linalg.norm(a))、print(np.linalg.norm(b))（应都 √5 ≈ 2.236）
#    a_hat = a / np.linalg.norm(a)，b_hat = b / np.linalg.norm(b)
#    print(a_hat @ b_hat)；print(np.allclose(a_hat @ b_hat, 0))   # 应 True
#
# 2) Example 3.7：x = (1, 1)、y = (-1, 1)
#    点积：print(x @ y)（应 0.0）
#    换内积 ⟨x, y⟩ = 2*x1*y1 + x2*y2：w = np.array([2., 1.])
#    xy = np.sum(w * x * y)      # 应 -1.0
#    xx = np.sum(w * x * x)      # 应 3.0
#    yy = np.sum(w * y * y)      # 应 3.0
#    cos_w = xy / np.sqrt(xx * yy)   # 应 -1/3 ≈ -0.3333
#    print(np.arccos(cos_w))；print(np.degrees(np.arccos(cos_w)))  # 1.911 rad、109.5°
#
# 3) 注释答：w * x * y 里 * 是按位相乘吗？为什么 np.sum 能当内积的分子？
import numpy as np
a = np.array([1,2],dtype=float)
b = np.array([2,-1],dtype=float)
print(a @ b)
print(np.linalg.norm(a))
print(np.linalg.norm(b))
a_hat = a / np.linalg.norm(a)
b_hat = b / np.linalg.norm(b)
print(a_hat @ b_hat)
print(np.allclose(a_hat @ b_hat,0))
x = np.array([1,1],dtype=float)
y = np.array([-1,1],dtype=float)
print(x @ y)
w = np.array([2.,1.])
xy = np.sum(w*x*y)
print(xy)
xx = np.sum(w*x*x)
print(xx)
yy = np.sum(w * y * y) 
print(yy)
cos_w = xy /np.sqrt(xx * yy)
print(cos_w)
print(np.arccos(cos_w))
print(np.degrees(np.arccos(cos_w)))

#是按位相乘，因为np.sum也是按位相加