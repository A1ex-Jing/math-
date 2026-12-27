# 数学 M1 · 第 2 课 · 概念 3「加法 / 数乘 / 转置 / 对称」· 真跑（NumPy 验证）
# 用法：把注释换/补成代码，运行，贴代码 + 输出。
#
# A = np.array([[1, 2, 3], [4, 5, 6]], dtype=float)
# B = np.array([[0, -1, 2], [3, 1, 0]], dtype=float)
# C = np.array([[2, -1], [-1, 3]], dtype=float)
# D = np.array([[1, 2], [3, 4]], dtype=float)
# E = np.array([[0, 1], [1, 0]], dtype=float)
# 1) print(A + B); print(3 * A)
# 2) print(A.T); print(A.T.shape); print(B.T)
# 3) print(np.allclose((A + B).T, A.T + B.T))            # True
# 4) print(np.allclose(C, C.T)); print(np.allclose(D, D.T))     # True False
#    print(np.allclose(C + E, (C + E).T))                # True
# 5) print(np.allclose(A[:, 0], A.T[0]))                 # True
# 6) try: print(A + C) except Exception as e: print(type(e).__name__, e)
#
# 注释答：A.T 的 shape 为什么是 (3, 2)？
import numpy as np
A = np.array([[1, 2, 3], [4, 5, 6]], dtype=float)
B = np.array([[0, -1, 2], [3, 1, 0]], dtype=float)
C = np.array([[2, -1], [-1, 3]], dtype=float)
D = np.array([[1, 2], [3, 4]], dtype=float)
E = np.array([[0, 1], [1, 0]], dtype=float)
print(A + B)
print(3*A)
print(A.T)
print(A.T.shape)
print(B.T)
print(np.allclose((A + B).T,A.T+B.T))
print(np.allclose((A + B).T, A.T + B.T))         
print(np.allclose(C, C.T)); print(np.allclose(D, D.T))    
print(np.allclose(C + E, (C + E).T))             
print(np.allclose(A[:, 0], A.T[0]))   
try:
    print(A+C)
except Exception as e:
    print(type(e).__name__,e)#因为行列位置交换了