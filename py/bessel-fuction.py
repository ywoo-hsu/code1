import numpy as np
import matplotlib.pyplot as plt
from scipy.special import jv  # jv(v, z)는 v차 제1종 베셀 함수입니다.

def plot_bessel():
    # 1. 데이터 설정 (x축 범위: 0부터 20까지)
    x = np.linspace(0, 20, 500)
    
    plt.figure(figsize=(10, 6))
    
    # 2. 여러 차수(n=0, 1, 2)의 베셀 함수 계산 및 그래프 작성
    for n in range(3):
        y = jv(n, x)
        plt.plot(x, y, label=f'J{n}(x)')
    
    # 3. 그래프 스타일링
    plt.title("First-kind Bessel Functions $J_n(x)$")
    plt.xlabel("x")
    plt.ylabel("Jn(x)")
    plt.axhline(0, color='black', linewidth=0.5) # x축 강조
    plt.grid(True, linestyle='--', alpha=0.7)
    plt.legend()
    plt.show()

if __name__ == "__main__":
    plot_bessel()