import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

# 1. 데이터 설정
x = np.linspace(-10, 10, 1000)
# 함수 f(t): 고정된 사각형 파동
f = np.where((x > -1) & (x < 1), 1.0, 0.0)
# 함수 g(t): 움직이는 사각형 파동
g = np.where((x > -1) & (x < 1), 1.0, 0.0)

# 합성곱 계산 (Full mode로 계산 후 x축에 맞게 슬라이싱)
conv_result = np.convolve(f, g, mode='same') * (x[1] - x[0])

# 2. 그래프 초기 설정
fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(10, 8))

# 첫 번째 그래프: f(t)와 움직이는 g(t-τ)
line_f, = ax1.plot(x, f, 'b-', label='f(τ) (Fixed)')
line_g, = ax1.plot([], [], 'r-', label='g(t-τ) (Moving)')
ax1.set_ylim(-0.2, 1.5)
ax1.set_title("Sliding Window: f(τ) and g(t-τ)")
ax1.legend()

# 두 번째 그래프: 결과물 (Convolution)
line_conv, = ax2.plot([], [], 'g-', lw=2, label='(f * g)(t)')
ax2.set_xlim(-10, 10)
ax2.set_ylim(-0.2, 2.5)
ax2.set_title("Convolution Result: (f * g)(t)")
ax2.legend()

# 3. 애니메이션 업데이트 함수
def update(frame):
    # g 함수를 이동시킴 (t 값 변경)
    t = x[frame]
    # g(t - tau) 시각화
    g_shifted = np.where(((x > t-1) & (x < t+1)), 1.0, 0.0)
    line_g.set_data(x, g_shifted)
    
    # 합성곱 결과 누적 시각화
    line_conv.set_data(x[:frame], conv_result[:frame])
    return line_g, line_conv

# 4. 애니메이션 실행
ani = FuncAnimation(fig, update, frames=len(x), interval=10, blit=True)

plt.tight_layout()
plt.show()