import glfw
from OpenGL.GL import *
import numpy as np

# 상태 관리 변수
control_points = []
selected_point_idx = None  # 현재 드래그 중인 점의 인덱스
DRAG_THRESHOLD = 0.05      # 점을 선택했다고 판단할 거리 임계값

def draw_bezier():
    if len(control_points) < 4:
        return

    # 1. 가이드 라인 (회색)
    glColor3f(0.4, 0.4, 0.4)
    glBegin(GL_LINE_STRIP)
    for p in control_points:
        glVertex2f(p[0], p[1])
    glEnd()

    # 2. 베지어 곡선 (노란색)
    glColor3f(1.0, 1.0, 0.0)
    glLineWidth(2.0)
    glBegin(GL_LINE_STRIP)
    p0, p1, p2, p3 = control_points
    for t in np.linspace(0, 1, 100):
        bx = (1-t)**3 * p0[0] + 3*(1-t)**2 * t * p1[0] + 3*(1-t) * t**2 * p2[0] + t**3 * p3[0]
        by = (1-t)**3 * p0[1] + 3*(1-t)**2 * t * p1[1] + 3*(1-t) * t**2 * p2[1] + t**3 * p3[1]
        glVertex2f(bx, by)
    glEnd()

def get_gl_coords(window, xpixel, ypixel):
    """화면 좌표를 OpenGL NDC 좌표로 변환"""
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
            # 1. 기존 점들 중 마우스 위치와 가까운 점이 있는지 확인 (선택)
            for i, p in enumerate(control_points):
                distance = np.sqrt((p[0] - gx)**2 + (p[1] - gy)**2)
                if distance < DRAG_THRESHOLD:
                    selected_point_idx = i
                    return

            # 2. 선택된 점이 없고, 아직 점이 4개가 안 되었다면 새로 추가
            if len(control_points) < 4:
                control_points.append([gx, gy])
            # 3. 이미 4개가 있는데 빈 공간을 누르면 초기화 (선택 사항)
            # else:
            #     control_points = [[gx, gy]]

        elif action == glfw.RELEASE:
            selected_point_idx = None

def cursor_pos_callback(window, xpos, ypos):
    global selected_point_idx, control_points

    # 점이 선택된 상태에서 마우스가 움직이면 해당 점의 좌표 업데이트
    if selected_point_idx is not None:
        gx, gy = get_gl_coords(window, xpos, ypos)
        control_points[selected_point_idx] = [gx, gy]

def main():
    if not glfw.init(): return
    window = glfw.create_window(800, 600, "Drag Bezier Control Points", None, None)
    glfw.make_context_current(window)

    # 콜백 등록
    glfw.set_mouse_button_callback(window, mouse_button_callback)
    glfw.set_cursor_pos_callback(window, cursor_pos_callback)

    while not glfw.window_should_close(window):
        glClearColor(0.1, 0.1, 0.1, 1.0)
        glClear(GL_COLOR_BUFFER_BIT)

        # 제어점 그리기
        glPointSize(10.0)
        glBegin(GL_POINTS)
        for i, p in enumerate(control_points):
            # 선택된 점은 녹색, 나머지는 빨간색
            if i == selected_point_idx: glColor3f(0.0, 1.0, 0.0)
            else: glColor3f(1.0, 0.0, 0.0)
            glVertex2f(p[0], p[1])
        glEnd()

        draw_bezier()
        glfw.swap_buffers(window)
        glfw.poll_events()

    glfw.terminate()

if __name__ == "__main__":
    main()