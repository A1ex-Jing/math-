# 数学 M1 · 第 1 课 · 概念 1「向量是什么」· 第 4 题 真跑（NumPy 验证）
# 要求：先手写结果再跑，或跑完对照自己第 2 题的手算答案，把不一致的地方标出来。
#
# 1) 用 np.array 建 a、b（float）：a = (2, -1, 3)，b = (1, 4, -2)。
# 2) 算并打印：a + b、a - b、3 * a、2 * a - 3 * b。
# 3) 验证 3 * (a + b) 与 3 * a + 3 * b 是否相等（例如用 np.allclose 或直接相减看是不是全 0）。
# 4) 打印 type(a)、a.shape、a.dtype。
# 5) 注释里回答：a 是 list 还是 ndarray？shape 是几？dtype 是什么？
import numpy as np
a=np.array([2,-1,3],dtype=float) 
b=np.array([1,4,-2],dtype=float)
print(a + b)
print(a - b)
print(3 * a)
print((2 * a )- (3 * b))
print(type(a))
print(a.shape)
print(a.dtype)
print(np.allclose(3 * (a + b), 3 * a + 3 * b))
# 注：原文件末尾有两行复制残留（print(u @ u) / pri，u 未定义会 NameError），
# 收入本仓库时已删除这两行，其余内容与学习当时的文件一致。
#a是ndarray，shape是1维元组有三个元素，dtype是小数
