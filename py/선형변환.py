import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

# 1. 설정 및 데이터 준비
fig, ax = plt.subplots(figsize=(7, 7))
n_frames = 60  # 애니메이션 프레임 수

# 격자 생성
grid_range = np.linspace(-5, 5, 11)
x, y = np.meshgrid(grid_range, grid_range)
points = np.vstack([x.flatten(), y.flatten()])

# 목표 변환 행렬 (원하는 대로 수정해 보세요!)
# 예: [[1, 2], [2, 1]] (Shear + Stretch)
A = np.array([[1, 2], 
              [2, 1]])
I = np.eye(2)  # 시작점 (단위 행렬)

def update(frame):
    ax.clear()
    
    # 시간에 따른 행렬 보간: M = I + (A - I) * t
    t = frame / n_frames
    current_matrix = I + (A - I) * t
    
    # 변환 적용
    transformed_points = current_matrix @ points
    xt = transformed_points[0, :].reshape(x.shape)
    yt = transformed_points[1, :].reshape(y.shape)
    
    # 격자 그리기
    for i in range(len(grid_range)):
        ax.plot(xt[i, :], yt[i, :], color='blue', alpha=0.3, lw=1) # 가로선
        ax.plot(xt[:, i], yt[:, i], color='blue', alpha=0.3, lw=1) # 세로선
    
    # 기저 벡터 시각화 (i-hat: 빨강, j-hat: 초록)
    v_i = current_matrix @ np.array([1, 0])
    v_j = current_matrix @ np.array([0, 1])
    ax.quiver([0, 0], [0, 0], [v_i[0], v_j[0]], [v_i[1], v_j[1]], 
              color=['red', 'green'], angles='xy', scale_units='xy', scale=1, zorder=5)
    
    # 그래프 설정
    ax.set_xlim(-10, 10)
    ax.set_ylim(-10, 10)
    ax.set_aspect('equal')
    ax.grid(True, linestyle='--', alpha=0.5)
    ax.set_title(f"Linear Transformation (t={t:.2f})")

# 애니메이션 실행
ani = FuncAnimation(fig, update, frames=n_frames, interval=50, repeat=True)
plt.show()