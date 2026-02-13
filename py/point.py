import glfw
from OpenGL.GL import *

# 클릭한 좌표들을 저장할 리스트
points = []

def mouse_button_callback(window, button, action, mods):
    if button == glfw.MOUSE_BUTTON_LEFT and action == glfw.PRESS:
        # 1. 윈도우 상의 픽셀 좌표 가져오기
        xpos, ypos = glfw.get_cursor_pos(window)
        width, height = glfw.get_window_size(window)

        # 2. OpenGL 좌표(-1 ~ 1)로 변환
        gl_x = (xpos / width) * 2 - 1
        gl_y = 1 - (ypos / height) * 2
        
        points.append((gl_x, gl_y))

def main():
    if not glfw.init(): return
    window = glfw.create_window(800, 600, "Mouse Event", None, None)
    glfw.make_context_current(window)
    
    # 콜백 등록
    glfw.set_mouse_button_callback(window, mouse_button_callback)

    while not glfw.window_should_close(window):
        glClear(GL_COLOR_BUFFER_BIT)

        # 저장된 좌표들에 점 그리기
        glPointSize(10.0) # 점 크기
        glBegin(GL_POINTS)
        for p in points:
            glVertex2f(p[0], p[1])
        glEnd()

        glfw.swap_buffers(window)
        glfw.poll_events()

    glfw.terminate()

if __name__ == "__main__":
    main()