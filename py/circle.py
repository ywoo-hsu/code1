import glfw
from OpenGL.GL import *
import math

# 전역 변수 설정
start_x, start_y = 0, 0
current_x, current_y = 0, 0
is_dragging = False
circles = []  # 그린 원들을 저장하는 리스트 (중심x, 중심y, 반지름)

def draw_circle(cx, cy, r, segments=100):
    """원점을 기준으로 원을 그리는 함수"""
    glBegin(GL_LINE_LOOP)
    for i in range(segments):
        theta = 2.0 * math.pi * i / segments
        x = r * math.cos(theta)
        y = r * math.sin(theta)
        glVertex2f(x + cx, y + cy)
    glEnd()

def mouse_button_callback(window, button, action, mods):
    global start_x, start_y, is_dragging, current_x, current_y

    if button == glfw.MOUSE_BUTTON_LEFT:
        x, y = glfw.get_cursor_pos(window)
        # 화면 좌표를 OpenGL 좌표(-1 to 1)로 변환
        width, height = glfw.get_window_size(window)
        nx = (x / width) * 2 - 1
        ny = 1 - (y / height) * 2

        if action == glfw.PRESS:
            start_x, start_y = nx, ny
            current_x, current_y = nx, ny
            is_dragging = True
        elif action == glfw.RELEASE:
            radius = math.sqrt((nx - start_x)**2 + (ny - start_y)**2)
            circles.append((start_x, start_y, radius))
            is_dragging = False

def cursor_pos_callback(window, xpos, ypos):
    global current_x, current_y
    if is_dragging:
        width, height = glfw.get_window_size(window)
        current_x = (xpos / width) * 2 - 1
        current_y = 1 - (ypos / height) * 2

def main():
    if not glfw.init():
        return

    window = glfw.create_window(800, 800, "OpenGL Circle Drawer", None, None)
    if not window:
        glfw.terminate()
        return

    glfw.make_context_current(window)
    glfw.set_mouse_button_callback(window, mouse_button_callback)
    glfw.set_cursor_pos_callback(window, cursor_pos_callback)

    while not glfw.window_should_close(window):
        glClear(GL_COLOR_BUFFER_BIT)
        glLoadIdentity()

        # 이미 확정된 원들 그리기 (흰색)
        glColor3f(1.0, 1.0, 1.0)
        for cx, cy, r in circles:
            draw_circle(cx, cy, r)

        # 현재 드래그 중인 가이드 원 그리기 (노란색)
        if is_dragging:
            glColor3f(1.0, 1.0, 0.0)
            radius = math.sqrt((current_x - start_x)**2 + (current_y - start_y)**2)
            draw_circle(start_x, start_y, radius)

        glfw.swap_buffers(window)
        glfw.poll_events()

    glfw.terminate()

if __name__ == "__main__":
    main()