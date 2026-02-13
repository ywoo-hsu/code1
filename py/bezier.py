import glfw
from OpenGL.GL import *
import numpy as np

# 클릭한 제어점들을 저장할 리스트
control_points = []

def draw_bezier():
    """저장된 4개의 점을 이용해 베지어 곡선을 그림"""
    if len(control_points) < 4:
        return

    # 1. 제어점들을 연결하는 가이드 라인 (회색)
    glColor3f(0.4, 0.4, 0.4)
    glBegin(GL_LINE_STRIP)
    for p in control_points:
        glVertex2f(p[0], p[1])
    glEnd()

    # 2. 베지어 곡선 계산 및 그리기 (노란색)
    glColor3f(1.0, 1.0, 0.0)
    glLineWidth(2.0)
    glBegin(GL_LINE_STRIP)
    
    # t를 0에서 1까지 세분화하여 계산
    for t in np.linspace(0, 1, 100):
        p0, p1, p2, p3 = control_points
        # 3차 베지어 공식 적용
        bx = (1-t)**3 * p0[0] + 3*(1-t)**2 * t * p1[0] + 3*(1-t) * t**2 * p2[0] + t**3 * p3[0]
        by = (1-t)**3 * p0[1] + 3*(1-t)**2 * t * p1[1] + 3*(1-t) * t**2 * p2[1] + t**3 * p3[1]
        glVertex2f(bx, by)
    glEnd()

def mouse_button_callback(window, button, action, mods):
    if button == glfw.MOUSE_BUTTON_LEFT and action == glfw.PRESS:
        if len(control_points) >= 4:
            control_points.clear()  # 점이 4개 차면 새로 시작하기 위해 비움

        xpos, ypos = glfw.get_cursor_pos(window)
        width, height = glfw.get_window_size(window)

        # 좌표 변환: Pixel -> OpenGL NDC
        gl_x = (xpos / width) * 2 - 1
        gl_y = 1 - (ypos / height) * 2
        
        control_points.append((gl_x, gl_y))

def main():
    if not glfw.init():
        return
    
    window = glfw.create_window(800, 600, "Bezier Curve (Click 4 points)", None, None)
    if not window:
        glfw.terminate()
        return

    glfw.make_context_current(window)
    glfw.set_mouse_button_callback(window, mouse_button_callback)

    while not glfw.window_should_close(window):
        glClearColor(0.1, 0.1, 0.1, 1.0)
        glClear(GL_COLOR_BUFFER_BIT)

        # 클릭한 제어점 표시 (빨간색 점)
        glPointSize(8.0)
        glBegin(GL_POINTS)
        glColor3f(1.0, 0.0, 0.0)
        for p in control_points:
            glVertex2f(p[0], p[1])
        glEnd()

        # 베지어 곡선 및 가이드라인 그리기
        draw_bezier()

        glfw.swap_buffers(window)
        glfw.poll_events()

    glfw.terminate()

if __name__ == "__main__":
    main()