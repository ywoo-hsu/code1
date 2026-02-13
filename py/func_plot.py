# -*- coding: utf-8 -*-


import numpy as np
import matplotlib.pyplot as plt
# from mpl_toolkits.mplot3d import Axes3D  # 3D plotting

# x, y 범위 설정
x = np.linspace(-2*np.pi, 2*np.pi, 100)
y = np.linspace(-2*np.pi, 2*np.pi, 100)

# 격자 생성
X, Y = np.meshgrid(x, y)

# 함수 정의
Z = np.sin(X) + np.cos(Y)

# 3D 그래프 그리기
fig = plt.figure(figsize=(8, 6))
ax = fig.add_subplot(111, projection='3d')

surface = ax.plot_surface(X, Y, Z, cmap='viridis')

# 축 라벨
ax.set_xlabel('x')
ax.set_ylabel('y')
ax.set_zlabel('f(x, y)')

# 컬러바 추가
fig.colorbar(surface, shrink=0.5, aspect=10)

plt.show()

input("aaa")