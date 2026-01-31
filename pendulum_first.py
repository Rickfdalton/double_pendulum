import sympy as sp
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

# ==========================
# Step 1: Symbolic derivation
# ==========================
t = sp.symbols('t')
m1, m2, l1, l2, g = sp.symbols('m1 m2 l1 l2 g')

# Generalized coordinates
theta1 = sp.Function('theta1')(t)
theta2 = sp.Function('theta2')(t)

# Positions of masses
x1 = l1 * sp.sin(theta1)
y1 = -l1 * sp.cos(theta1)
x2 = x1 + l2 * sp.sin(theta2)
y2 = y1 - l2 * sp.cos(theta2)

# Velocities
x1_dot = sp.diff(x1, t)
y1_dot = sp.diff(y1, t)
x2_dot = sp.diff(x2, t)
y2_dot = sp.diff(y2, t)

# Kinetic and potential energy
T = 0.5*m1*(x1_dot**2 + y1_dot**2) + 0.5*m2*(x2_dot**2 + y2_dot**2)
V = m1*g*y1 + m2*g*y2
L = T - V

# Euler-Lagrange equations
EL1 = sp.diff(sp.diff(L, sp.diff(theta1, t)), t) - sp.diff(L, theta1)
EL2 = sp.diff(sp.diff(L, sp.diff(theta2, t)), t) - sp.diff(L, theta2)

# ==========================
# Step 2: Solve for second derivatives
# ==========================
theta1_dd = sp.symbols('theta1_dd')  # θ̈1
theta2_dd = sp.symbols('theta2_dd')  # θ̈2
theta1_dot = sp.symbols('theta1_dot')  # ω1
theta2_dot = sp.symbols('theta2_dot')  # ω2

# Replace first and second derivatives with symbols
subs_dict = {
    sp.Derivative(theta1, t, t): theta1_dd,
    sp.Derivative(theta2, t, t): theta2_dd,
    sp.Derivative(theta1, t): theta1_dot,
    sp.Derivative(theta2, t): theta2_dot
}

EL1_sub = EL1.subs(subs_dict)
EL2_sub = EL2.subs(subs_dict)

# Solve for theta1_dd and theta2_dd
sol = sp.solve([EL1_sub, EL2_sub], (theta1_dd, theta2_dd))
alpha1_expr = sol[theta1_dd]
alpha2_expr = sol[theta2_dd]

# ==========================
# Step 3: Lambdify numeric functions
# ==========================
alpha1_func = sp.lambdify((theta1, theta2, theta1_dot, theta2_dot, m1, m2, l1, l2, g), alpha1_expr, 'numpy')
alpha2_func = sp.lambdify((theta1, theta2, theta1_dot, theta2_dot, m1, m2, l1, l2, g), alpha2_expr, 'numpy')

# ==========================
# Step 4: Simulation setup
# ==========================
m1_val = m2_val = 1.0
l1_val = l2_val = 1.0
g_val = 9.81
dt = 0.01
steps = 3000

theta1_val = np.pi/2
theta2_val = np.pi/2
omega1_val = 0.0
omega2_val = 0.0

x1_list, y1_list = [], []
x2_list, y2_list = [], []

# ==========================
# Step 5: Simulation loop
# ==========================
for _ in range(steps):
    a1 = alpha1_func(theta1_val, theta2_val, omega1_val, omega2_val,
                      m1_val, m2_val, l1_val, l2_val, g_val)
    a2 = alpha2_func(theta1_val, theta2_val, omega1_val, omega2_val,
                      m1_val, m2_val, l1_val, l2_val, g_val)

    omega1_val += a1 * dt
    omega2_val += a2 * dt
    theta1_val += omega1_val * dt
    theta2_val += omega2_val * dt

    x1 = l1_val * np.sin(theta1_val)
    y1 = -l1_val * np.cos(theta1_val)
    x2 = x1 + l2_val * np.sin(theta2_val)
    y2 = y1 - l2_val * np.cos(theta2_val)

    x1_list.append(x1)
    y1_list.append(y1)
    x2_list.append(x2)
    y2_list.append(y2)

# ==========================
# Step 6: Animation
# ==========================
fig, ax = plt.subplots()
ax.set_xlim(-2.5, 2.5)
ax.set_ylim(-2.5, 2.5)
ax.set_aspect('equal')
ax.set_facecolor('black')
ax.set_title("Double Pendulum (First-Principles)")

line1, = ax.plot([], [], 'o-', lw=2, color='white')
line2, = ax.plot([], [], 'o-', lw=2, color='white')
trail, = ax.plot([], [], lw=1, color='red')

def update(i):
    line1.set_data([0, x1_list[i]], [0, y1_list[i]])
    line2.set_data([x1_list[i], x2_list[i]], [y1_list[i], y2_list[i]])
    trail.set_data(x2_list[:i+1], y2_list[:i+1])
    return line1, line2, trail

ani = FuncAnimation(fig, update, frames=steps, interval=16, blit=True)
plt.show()
