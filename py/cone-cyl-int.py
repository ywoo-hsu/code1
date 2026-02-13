import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D

def plot_cone_cylinder_intersection():
    fig = plt.figure(figsize=(10, 8))
    ax = fig.add_subplot(111, projection='3d')

    # 1. 원뿔(Cone) 데이터 생성: z = sqrt(x^2 + y^2)
    r_c = np.linspace(0, 4, 30)
    theta_c = np.linspace(0, 2 * np.pi, 60)
    R_c, T_c = np.meshgrid(r_c, theta_c)
    x_cone = R_c * np.cos(T_c)
    y_cone = R_c * np.sin(T_c)
    z_cone = R_c

    # 2. 원기둥(Cylinder) 데이터 생성: (x-xc)^2 + y^2 = rc^2
    # 중심 xc=1.5, 반지름 rc=1.2로 설정
    xc, rc = 1.5, 1.2
    theta_cyl = np.linspace(0, 2 * np.pi, 60)
    z_cyl_vals = np.linspace(0, 4, 30)
    T_cyl, Z_cyl = np.meshgrid(theta_cyl, z_cyl_vals)
    x_cyl = xc + rc * np.cos(T_cyl)
    y_cyl = rc * np.sin(T_cyl)
    z_cyl = Z_cyl

    # 3. 교차선 계산 (수치적 접근)
    # 원기둥의 표면 좌표 (x, y)를 원뿔 방정식 z = sqrt(x^2 + y^2)에 대입
    theta_int = np.linspace(0, 2 * np.pi, 200)
    x_int = xc + rc * np.cos(theta_int)
    y_int = rc * np.sin(theta_int)
    z_int = np.sqrt(x_int**2 + y_int**2) # 원뿔 표면과 만나는 높이

    # 도형 그리기
    ax.plot_surface(x_cone, y_cone, z_cone, color='gray', alpha=0.2, rstride=4, cstride=4)
    ax.plot_surface(x_cyl, y_cyl, z_cyl, color='blue', alpha=0.2, rstride=4, cstride=4)
    
    # 교차선 그리기
    ax.plot(x_int, y_int, z_int, color='magenta', linewidth=4, label='Intersection Curve')

    ax.set_xlabel('X')
    ax.set_ylabel('Y')
    ax.set_zlabel('Z')
    ax.set_title('Intersection of Cone and Cylinder')
    ax.legend()
    ax.view_init(elev=25, azim=30)
    
    plt.show()

plot_cone_cylinder_intersection()