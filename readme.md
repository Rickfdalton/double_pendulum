# Double Pendulum Simulation – Theory

## Overview

The **double pendulum** is a classical physics system consisting of **two rigid rods connected end-to-end** with point masses at their ends. The first rod is attached to a fixed pivot, while the second rod hangs from the end of the first. This system exhibits **rich, nonlinear dynamics**, including **chaotic motion**, even under simple initial conditions.  

The double pendulum is widely studied in **mechanics, chaos theory, and dynamical systems**.

---

## Lagrangian Mechanics

To analyze the double pendulum from **first principles**, we use **Lagrangian mechanics**, which is particularly suited for systems with constraints.

### 1. Generalized Coordinates

Let `θ1(t)` and `θ2(t)` be the angles of the first and second rods with respect to the vertical. These serve as the **generalized coordinates** for the system.

### 2. Kinetic Energy (T)

The kinetic energy is the sum of the energies of both masses:

T = 1/2 * m1 * (v1x^2 + v1y^2) + 1/2 * m2 * (v2x^2 + v2y^2)


where `vix` and `viy` are the horizontal and vertical velocities of mass `i`.

### 3. Potential Energy (V)

The potential energy arises from gravity:

V = m1 * g * y1 + m2 * g * y2


where `y1` and `y2` are the vertical positions of the masses.

### 4. Lagrangian (L)

The Lagrangian is defined as:

L = T - V


### 5. Euler-Lagrange Equations

For each generalized coordinate `θi`:

d/dt (∂L/∂θ̇i) - ∂L/∂θi = 0


Applying this for both `θ1` and `θ2` produces **two coupled, second-order differential equations** describing the motion.

---

## Dynamics and Chaos

- The double pendulum is a **nonlinear system**: small changes in initial conditions lead to **drastically different trajectories** over time.  
- It exhibits **deterministic chaos**, making it a canonical example in the study of chaotic systems.  
- For small angles, the system approximates **linear simple pendulums**, but for larger angles or high energies, the nonlinear effects dominate.

---

## Numerical Simulation

- Solving the Euler-Lagrange equations analytically is **impractical** due to nonlinearity.  
- **Numerical integration methods**, such as **Euler or Runge-Kutta**, are used to simulate the motion.  
- The simulation computes positions of both masses over time and can animate the trajectory, visualizing the chaotic behavior.  

---

## Applications

- Studying **nonlinear dynamics** and **chaotic systems**.  
- Testing **numerical integration and simulation techniques**.  
- Demonstrating principles of **mechanics** and **Lagrangian formulation** in physics education.  
