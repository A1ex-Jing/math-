# 数学 M1 · 第 1 课 · 概念 4「夹角、余弦相似度」· 真跑（NumPy 验证）
# 用法：把下面注释换/补成代码，运行，贴代码 + 输出。
#
# 公式：cos ω = (x @ y) / (np.linalg.norm(x) * np.linalg.norm(y))
#       ω = np.arccos(cos)   → 弧度；np.degrees(ω) → 度
#
# 1) Example 3.6：x1 = (1, 1)、y1 = (1, 2)，建数组（float）
#    cos1 = (x1 @ y1) / (np.linalg.norm(x1) * np.linalg.norm(y1))
#    print(cos1)；print(np.arccos(cos1))；print(np.degrees(np.arccos(cos1)))
#    对照：3/√10 ≈ 0.9487；ω ≈ 0.322 rad ≈ 18.4°
#
# 2) u = (2, -1, 3)、v = (1, 4, -2)：同样算 cos2、ω（弧度）、度；对照 ≈ -0.4666、2.056 rad、117.8°
#
# 3) 单位化：u_hat = u / np.linalg.norm(u)，v_hat = v / np.linalg.norm(v)
#    print(u_hat @ v_hat)；print(np.allclose(u_hat @ v_hat, cos2))   # 应 True
#
# 4) 注释里答：np.arccos 的输出单位是什么、取值范围是什么？np.degrees 做什么？
import numpy as np
x1 = np.array([1,1],dtype=float)
y1 = np.array([1,2],dtype=float)
cosw = (x1 @ y1)/(np.linalg.norm(x1)*np.linalg.norm(y1))
print(cosw)
w = np.arccos(cosw)
print(w)
print(np.degrees(w))
u = np.array([2,-1,3],dtype=float)
v = np.array([1,4,-2],dtype=float)
cos2 = (u@v)/(np.linalg.norm(u)*np.linalg.norm(v))
print(cos2)
print(np.arccos(cos2))
print(np.degrees(np.arccos(cos2))) 
x2 = np.array([5,3,0],dtype=float)
y2 = np.array([4,4,1],dtype=float)
cos3 = (x2 @ y2)/(np.linalg.norm(x2)*np.linalg.norm(y2))
print(cos3)
u_hat = u/np.linalg.norm(u)
v_hat = v/np.linalg.norm(v)
print(u_hat @ v_hat)
print(np.allclose(u_hat @ v_hat,cos2))#这一步意思是说明算出来的cos数值与长度无关吗？
#弧度,取值范围0到Π，np.degrees转化为角度