import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

# 1. 행렬 설정 (고유값과 고유벡터 계산)
A = np.array([[2, 1], 
              [1, 2]])
eigenvalues, eigenvectors = np.linalg.eig(A)

# 시각화를 위한 설정
fig, ax = plt.subplots(figsize=(8, 8))
n_frames = 80

# 샘플 벡터들 (고유벡터와 일반 벡터 비교용)
# v1, v2는 실제 고유벡터, v_rand는 일반 벡터
v1 = eigenvectors[:, 0]
v2 = eigenvectors[:, 1]
v_rand = np.array([1, 0]) # 변환 시 방향이 변하는 일반 벡터

def update(frame):
    ax.clear()
    t = frame / n_frames
    # 선형 보간: I -> A
    current_matrix = np.eye(2) + (A - np.eye(2)) * t
    
    # 벡터 변환
    curr_v1 = current_matrix @ v1
    curr_v2 = current_matrix @ v2
    curr_vr = current_matrix @ v_rand
    
    # 격자 변환 시각화 (배경)
    grid_range = np.linspace(-3, 3, 7)
    x, y = np.meshgrid(grid_range, grid_range)
    points = np.vstack([x.flatten(), y.flatten()])
    trans_points = current_matrix @ points
    ax.scatter(trans_points[0], trans_points[1], color='gray', alpha=0.2, s=10)

    # 벡터 그리기
    # 고유벡터 1 (황금색)
    ax.quiver(0, 0, curr_v1[0], curr_v1[1], color='orange', angles='xy', scale_units='xy', scale=1, label=f'Eigenvector 1 (λ={eigenvalues[0]:.1f})')
    # 고유벡터 2 (노란색)
    ax.quiver(0, 0, curr_v2[0], curr_v2[1], color='gold', angles='xy', scale_units='xy', scale=1, label=f'Eigenvector 2 (λ={eigenvalues[1]:.1f})')
    # 일반 벡터 (파란색)
    ax.quiver(0, 0, curr_vr[0], curr_vr[1], color='blue', angles='xy', scale_units='xy', scale=1, label='Normal Vector')

    # 설정
    ax.set_xlim(-5, 5)
    ax.set_ylim(-5, 5)
    ax.set_aspect('equal')
    ax.legend(loc='upper left')
    ax.set_title(f"Transformation in progress... t={t:.2f}")
    ax.grid(True, alpha=0.3)

ani = FuncAnimation(fig, update, frames=n_frames, interval=50, repeat=True)
plt.show()