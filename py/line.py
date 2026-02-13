import glfw
from OpenGL.GL import *

def main():
    # 1. GLFW 초기화
    if not glfw.init():
        return

    # 2. 창 생성
    window = glfw.create_window(800, 600, "OpenGL Line Drawing", None, None)
    if not window:
        glfw.terminate()
        return

    glfw.make_context_current(window)

    # 루프 시작
    while not glfw.window_should_close(window):
        # 배경 화면을 검은색으로 지우기
        glClear(GL_COLOR_BUFFER_BIT)

        # --- 직선 그리기 시작 ---
        glBegin(GL_LINES)       # "지금부터 선을 그리겠다"고 선언
        glColor3f(1.0, 1.0, 1.0) # 선 색상 (R, G, B) - 흰색
        glVertex2f(-0.5, -0.5)  # 시작점 (x, y)
        glVertex2f(0.5, 0.5)    # 끝점 (x, y)
        glEnd()                 # 그리기 종료
        # --- 직선 그리기 끝 ---

        glfw.swap_buffers(window)
        glfw.poll_events()

    glfw.terminate()

if __name__ == "__main__":
    main()