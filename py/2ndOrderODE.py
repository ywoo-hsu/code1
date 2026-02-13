import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import odeint

# 1. 미분 방정식 정의
# 2계 미분 방정식을 두 개의 1계 미분 방정식으로 변환합니다.
# y'' = (f(t) - b*y' - c*y) / a
def model(z, t, a, b, c):
    y, v = z  # z는 [y, y'] 형태의 리스트
    dydt = v
    dvdt = (-b*v - c*y) / a
    return [dydt, dvdt]

# 2. 사용자로부터 계수 입력 받기
print("2계 상미분 방정식: ay'' + by' + cy = 0 형태의 계수를 입력하세요.")
a = float(input("계수 a (y''의 계수): "))
b = float(input("계수 b (y'의 계수): "))
c = float(input("계수 c (y의 계수): "))

y0_val = float(input("초기값 y(0): "))
v0_val = float(input("초기값 y'(0): "))

# 3. 초기 조건 및 시간 범위 설정
z0 = [y0_val, v0_val]
t = np.linspace(0, 20, 1000)  # 0초부터 20초까지 1000개 구간

# 4. 방정식 풀기 (odeint 사용)
results = odeint(model, z0, t, args=(a, b, c))

# 5. 결과 시각화
plt.figure(figsize=(10, 5))
plt.plot(t, results[:, 0], 'b-', label='y(t) - Position')
plt.plot(t, results[:, 1], 'r--', label="y'(t) - Velocity")

plt.title(f"Solution of {a}y'' + {b}y' + {c}y = 0")
plt.xlabel('Time (t)')
plt.ylabel('Response')
plt.grid(True)
plt.legend()
plt.show()