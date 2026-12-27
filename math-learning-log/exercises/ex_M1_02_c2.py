# 数学 M1 · 第 2 课 · 概念 2「矩阵 = 线性变换」· 真跑（NumPy 验证）
# 用法：把注释换/补成代码，运行，贴代码 + 输出。
#
# e1 = np.array([1., 0.]); e2 = np.array([0., 1.])
# A = np.array([[2., 0.], [0., 3.]])
# 1) print(A @ e1); print(A @ e2); print(A @ np.array([1., 1.]))
# 2) print(np.allclose(A @ e1, A[:, 0])); print(np.allclose(A @ e2, A[:, 1]))   # True True
# 3) R = np.array([[0., -1.], [1., 0.]])
#    print(R @ e1); print(R @ e2); print(R @ np.array([1., 1.]))
#    print(R @ (R @ e1))            # 转两次 → [-1. 0.]
# 4) th = np.pi / 4
#    R45 = np.array([[np.cos(th), -np.sin(th)], [np.sin(th), np.cos(th)]])
#    x = np.array([1., 1.])
#    print(R45 @ x)
#    print(np.linalg.norm(R45 @ x), np.linalg.norm(x))                    # 都 ≈ 1.4142
#    print(np.allclose(np.linalg.norm(R45 @ x), np.linalg.norm(x)))       # True
#
# 注释答：A @ e1 和 A[:, 0] 为什么相等？
import numpy as np
e1 = np.array([1.,0.])
e2 = np.array([0.,1.])
A = np.array([[2.,0.],[0.,3.]])
print(A @ e1)
print(A @ e2)
print(A @ np.array([1.,1.]))
print(np.allclose(A @ e1,A[:,0]))
print(np.allclose(A @ e2,A[:,1]))
R = np.array([[0., -1.], [1., 0.]])
print(R @ e1)
print(R @ e2)
print(R @ np.array([1.,1.]))
print(R @ (R @ e1)) 
th = np.pi/4
r45 = np.array([[np.cos(th),-np.sin(th)],[np.sin(th),np.cos(th)]])
x = np.array([1.,1.])
print(r45 @ x)
print(np.linalg.norm(r45 @ x),np.linalg.norm(x))
print(np.allclose(np.linalg.norm(r45 @ x), np.linalg.norm(x)))
#因为二者都表示矩阵a的第一列