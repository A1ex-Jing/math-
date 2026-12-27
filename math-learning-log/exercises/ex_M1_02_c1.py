# 数学 M1 · 第 2 课 · 概念 1「矩阵 / 矩阵乘向量」· 真跑（NumPy 验证）
# 用法：把注释换/补成代码，运行，贴代码 + 输出。
#
# A = np.array([[1, 2, 3], [4, 5, 6]], dtype=float)   # 2 行 3 列
# x = np.array([1, 0, -1], dtype=float)
# 1) print(A.shape); print(x.shape)          # 应 (2, 3)、(3,)
# 2) print(A @ x)                            # 应 [-2. -2.]
# 3) 行视角：print(np.sum(A * x, axis=1))     # 应 [-2. -2.]
# 4) 列视角：print(x[0]*A[:,0] + x[1]*A[:,1] + x[2]*A[:,2])   # 应 [-2. -2.]
# 5) e1 = np.array([1., 0., 0.])
#    print(A @ e1)                           # 应和 A[:,0] 一样
#    print(np.allclose(A @ e1, A[:,0]))      # True
# 6) 形状不匹配：try: print(A @ np.array([1., 2.])) except Exception as e: print(type(e).__name__, e)
#
# 注释答：1) A @ x 输出的 shape 是多少？ 2) 为什么 A * x 不是矩阵乘法（它算出来是什么形态）？
import numpy as np
A  = np.array([[1,2,3],[4,5,6]],dtype=float)
x = np.array([1,0,-1],dtype=float)
print(A.shape)
print(x.shape)
print(A @ x)
print(np.sum(A*x,axis=1))
print(x[0]*A[:,0] + x[1]*A[:,1] + x[2]*A[:,2]) 
e1 = np.array([1.,0.,0.])
e2 = np.array([0.,1.,0.])
print(A @ e1)
print(np.allclose(A @ e1, A[:,0]))
try:print(A @ np.array([1.,2.]))
except Exception  as e: 
    print(type(e).__name__, e)
#（2，）；因为a*x算出来只相乘不相加，算出来的还是一个矩阵,2*3的矩阵