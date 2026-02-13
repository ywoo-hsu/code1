import glfw
from OpenGL.GL import *
import numpy as np

# -------- Settings --------
U_CTRL = 4
V_CTRL = 4
NUM_POINTS = U_CTRL * V_CTRL  # 16

P_DEG = 3  # u degree (cubic)
Q_DEG = 3  # v degree (cubic)

DRAG_THRESHOLD = 0.05

# -------- State --------
control_points = []          # list of [x,y] length <= 16 (row-major: v row, u col)
selected_point_idx = None

# weights (NURBS)
weights = None  # numpy (V_CTRL, U_CTRL)

def make_open_uniform_knot(n, p):
    # n = num_ctrl-1
    m = n + p + 1
    U = np.zeros(m + 1, dtype=float)
    U[:p+1] = 0.0
    U[m-p:] = 1.0
    num_internal = m - 2*(p+1) + 1
    if num_internal > 0:
        internal = np.linspace(0, 1, num_internal + 2)[1:-1]
        U[p+1:m-p] = internal
    return U

def find_span(u, U, n, p):
    if u >= U[n+1]:
        return n
    return int(np.searchsorted(U, u, side="right") - 1)

def basis_funs(span, u, p, U):
    """Cox–de Boor basis function values N[0..p] at u for indices span-p..span."""
    N = np.zeros(p + 1, dtype=float)
    left = np.zeros(p + 1, dtype=float)
    right = np.zeros(p + 1, dtype=float)
    N[0] = 1.0
    for j in range(1, p + 1):
        left[j] = u - U[span + 1 - j]
        right[j] = U[span + j] - u
        saved = 0.0
        for r in range(0, j):
            denom = right[r + 1] + left[j - r]
            temp = 0.0 if denom == 0 else N[r] / denom
            N[r] = saved + right[r + 1] * temp
            saved = left[j - r] * temp
        N[j] = saved
    return N

def eval_nurbs_surface(u, v, P_grid, W_grid, U_knot, V_knot, p, q):
    """
    P_grid: shape (V_CTRL, U_CTRL, 2)
    W_grid: shape (V_CTRL, U_CTRL)
    """
    nu = U_CTRL - 1
    nv = V_CTRL - 1

    uspan = find_span(u, U_knot, nu, p)
    vspan = find_span(v, V_knot, nv, q)

    Nu = basis_funs(uspan, u, p, U_knot)  # length p+1
    Nv = basis_funs(vspan, v, q, V_knot)  # length q+1

    # Weighted tensor product sum
    Sw = np.zeros(2, dtype=float)
    wsum = 0.0

    # i indices: uspan-p .. uspan
    # j indices: vspan-q .. vspan
    for l in range(0, q + 1):
        j = vspan - q + l
        for k in range(0, p + 1):
            i = uspan - p + k
            w = W_grid[j, i]
            b = Nu[k] * Nv[l] * w
            Sw += b * P_grid[j, i]
            wsum += b

    if wsum == 0:
        return Sw
    return Sw / wsum

def get_gl_coords(window, xpixel, ypixel):
    width, height = glfw.get_window_size(window)
    gl_x = (xpixel / width) * 2 - 1
    gl_y = 1 - (ypixel / height) * 2
    return gl_x, gl_y

def mouse_button_callback(window, button, action, mods):
    global selected_point_idx, control_points, weights

    if button != glfw.MOUSE_BUTTON_LEFT:
        return

    xpos, ypos = glfw.get_cursor_pos(window)
    gx, gy = get_gl_coords(window, xpos, ypos)

    if action == glfw.PRESS:
        # select existing point
        for i, p in enumerate(control_points):
            dx = p[0] - gx
            dy = p[1] - gy
            if (dx*dx + dy*dy) ** 0.5 < DRAG_THRESHOLD:
                selected_point_idx = i
                return

        # add new point up to 16
        if len(control_points) < NUM_POINTS:
            control_points.append([gx, gy])
            if len(control_points) == NUM_POINTS:
                # init weights once
                weights = np.ones((V_CTRL, U_CTRL), dtype=float)

    elif action == glfw.RELEASE:
        selected_point_idx = None

def cursor_pos_callback(window, xpos, ypos):
    global selected_point_idx, control_points
    if selected_point_idx is None:
        return
    gx, gy = get_gl_coords(window, xpos, ypos)
    control_points[selected_point_idx] = [gx, gy]

def draw_control_net(P_grid):
    # draw control net (gray)
    glColor3f(0.4, 0.4, 0.4)
    # rows (v fixed)
    for j in range(V_CTRL):
        glBegin(GL_LINE_STRIP)
        for i in range(U_CTRL):
            x, y = P_grid[j, i]
            glVertex2f(float(x), float(y))
        glEnd()
    # cols (u fixed)
    for i in range(U_CTRL):
        glBegin(GL_LINE_STRIP)
        for j in range(V_CTRL):
            x, y = P_grid[j, i]
            glVertex2f(float(x), float(y))
        glEnd()

def draw_nurbs_surface_wire(P_grid, W_grid):
    # knots (open uniform)
    U_knot = make_open_uniform_knot(U_CTRL - 1, P_DEG)
    V_knot = make_open_uniform_knot(V_CTRL - 1, Q_DEG)

    # draw surface as wireframe grid in parameter space
    glColor3f(1.0, 1.0, 0.0)
    glLineWidth(2.0)

    umin, umax = U_knot[P_DEG], U_knot[U_CTRL]     # U[n+1] where n=U_CTRL-1 -> index U_CTRL
    vmin, vmax = V_knot[Q_DEG], V_knot[V_CTRL]

    Nu = 25  # tessellation
    Nv = 25

    us = np.linspace(umin, umax, Nu)
    vs = np.linspace(vmin, vmax, Nv)

    # constant-v lines (vary u)
    for v in vs:
        glBegin(GL_LINE_STRIP)
        for u in us:
            x, y = eval_nurbs_surface(u, v, P_grid, W_grid, U_knot, V_knot, P_DEG, Q_DEG)
            glVertex2f(float(x), float(y))
        glEnd()

    # constant-u lines (vary v)
    for u in us:
        glBegin(GL_LINE_STRIP)
        for v in vs:
            x, y = eval_nurbs_surface(u, v, P_grid, W_grid, U_knot, V_knot, P_DEG, Q_DEG)
            glVertex2f(float(x), float(y))
        glEnd()

def main():
    global weights

    if not glfw.init():
        return
    window = glfw.create_window(900, 700, "Drag NURBS Surface (4x4 control points)", None, None)
    glfw.make_context_current(window)

    glfw.set_mouse_button_callback(window, mouse_button_callback)
    glfw.set_cursor_pos_callback(window, cursor_pos_callback)

    while not glfw.window_should_close(window):
        glClearColor(0.1, 0.1, 0.1, 1.0)
        glClear(GL_COLOR_BUFFER_BIT)

        # draw points
        glPointSize(10.0)
        glBegin(GL_POINTS)
        for i, p in enumerate(control_points):
            if i == selected_point_idx:
                glColor3f(0.0, 1.0, 0.0)
            else:
                glColor3f(1.0, 0.0, 0.0)
            glVertex2f(p[0], p[1])
        glEnd()

        # if full 16 points exist -> draw control net + nurbs surface
        if len(control_points) == NUM_POINTS:
            P = np.array(control_points, dtype=float).reshape(V_CTRL, U_CTRL, 2)
            draw_control_net(P)
            draw_nurbs_surface_wire(P, weights)

        glfw.swap_buffers(window)
        glfw.poll_events()

    glfw.terminate()

if __name__ == "__main__":
    main()
