import glfw
from OpenGL.GL import *
import numpy as np

# 상태 관리 변수
control_points = []
selected_point_idx = None
DRAG_THRESHOLD = 0.05

DEGREE = 4              # B-spline degree
NUM_POINTS = 7          # control points count (n+1)

def make_open_uniform_knot(n, p):
    """
    n: control_points_count - 1
    p: degree
    returns knot vector U of length (n+p+2)
    open uniform (clamped): [0..0, internal..., 1..1]
    """
    m = n + p + 1
    U = np.zeros(m + 1, dtype=float)

    # clamped ends
    U[:p+1] = 0.0
    U[m-p:] = 1.0

    # internal knots
    num_internal = m - 2*(p+1) + 1  # count of internal knots
    if num_internal > 0:
        internal = np.linspace(0, 1, num_internal + 2)[1:-1]
        U[p+1:m-p] = internal

    return U

def find_knot_span(u, U, n, p):
    """Find span k such that U[k] <= u < U[k+1], with clamped end handling."""
    if u >= U[n+1]:
        return n
    return int(np.searchsorted(U, u, side='right') - 1)

def de_boor(u, p, U, P):
    """
    De Boor evaluation for B-spline curve.
    P: control points array shape (n+1, 2)
    """
    n = len(P) - 1
    k = find_knot_span(u, U, n, p)

    # copy affected control points
    d = [P[j].copy() for j in range(k - p, k + 1)]

    # de boor recursion
    for r in range(1, p + 1):
        for j in range(p, r - 1, -1):
            i = k - p + j
            denom = U[i + p + 1 - r] - U[i]
            alpha = 0.0 if denom == 0 else (u - U[i]) / denom
            d[j] = (1.0 - alpha) * d[j - 1] + alpha * d[j]

    return d[p]

def draw_bspline():
    if len(control_points) < NUM_POINTS:
        return

    P = np.array(control_points, dtype=float)
    n = NUM_POINTS - 1
    p = DEGREE

    # degree 4 with 5 control points -> valid
    U = make_open_uniform_knot(n, p)

    # 1) 가이드 라인 (회색)
    glColor3f(0.4, 0.4, 0.4)
    glBegin(GL_LINE_STRIP)
    for x, y in P:
        glVertex2f(x, y)
    glEnd()

    # 2) B-spline 곡선 (노란색)
    glColor3f(1.0, 1.0, 0.0)
    glLineWidth(2.0)
    glBegin(GL_LINE_STRIP)

    # 파라미터 구간: [U[p], U[n+1]] = [0, 1] (클램프라 사실상 0~1)
    us = np.linspace(U[p], U[n+1], 200)
    for u in us:
        x, y = de_boor(u, p, U, P)
        glVertex2f(float(x), float(y))

    glEnd()

def get_gl_coords(window, xpixel, ypixel):
    width, height = glfw.get_window_size(window)
    gl_x = (xpixel / width) * 2 - 1
    gl_y = 1 - (ypixel / height) * 2
    return gl_x, gl_y

def mouse_button_callback(window, button, action, mods):
    global selected_point_idx, control_points

    if button == glfw.MOUSE_BUTTON_LEFT:
        xpos, ypos = glfw.get_cursor_pos(window)
        gx, gy = get_gl_coords(window, xpos, ypos)

        if action == glfw.PRESS:
            # 기존 점 선택(드래그)
            for i, p in enumerate(control_points):
                dx = p[0] - gx
                dy = p[1] - gy
                if (dx*dx + dy*dy) ** 0.5 < DRAG_THRESHOLD:
                    selected_point_idx = i
                    return

            # 새 점 추가 (최대 5개)
            if len(control_points) < NUM_POINTS:
                control_points.append([gx, gy])

        elif action == glfw.RELEASE:
            selected_point_idx = None

def cursor_pos_callback(window, xpos, ypos):
    global selected_point_idx, control_points
    if selected_point_idx is not None:
        gx, gy = get_gl_coords(window, xpos, ypos)
        control_points[selected_point_idx] = [gx, gy]

def main():
    if not glfw.init():
        return
    window = glfw.create_window(800, 600, "Drag B-spline (degree 4, 7 points)", None, None)
    glfw.make_context_current(window)

    glfw.set_mouse_button_callback(window, mouse_button_callback)
    glfw.set_cursor_pos_callback(window, cursor_pos_callback)

    while not glfw.window_should_close(window):
        glClearColor(0.1, 0.1, 0.1, 1.0)
        glClear(GL_COLOR_BUFFER_BIT)

        # 제어점 그리기
        glPointSize(10.0)
        glBegin(GL_POINTS)
        for i, p in enumerate(control_points):
            if i == selected_point_idx:
                glColor3f(0.0, 1.0, 0.0)
            else:
                glColor3f(1.0, 0.0, 0.0)
            glVertex2f(p[0], p[1])
        glEnd()

        draw_bspline()
        glfw.swap_buffers(window)
        glfw.poll_events()

    glfw.terminate()

if __name__ == "__main__":
    main()
