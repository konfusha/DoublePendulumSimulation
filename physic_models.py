import numpy as np
import time

class DoublePendulum:
    def __init__(self, m1, m2, l1, l2, g):
        self.m1 = m1
        self.m2 = m2
        self.l1 = l1
        self.l2 = l2
        self.g = g
    
    def find_derivatives(self, t, y):
        theta1, theta2, omega1, omega2 = y
        delta = theta1 - theta2
        
        M = np.array([[(self.m1 + self.m2)*self.l1, self.m2*self.l2*np.cos(delta)], [self.l1*np.cos(delta), self.l2]])
        
        F = np.array([-self.m2*self.l2*omega2**2*np.sin(delta) - (self.m1 + self.m2)*self.g*np.sin(theta1),self.l1*omega1**2*np.sin(delta) -self.g*np.sin(theta2)])
    
        alpha = np.linalg.solve(M, F)
        
        return np.array([omega1, omega2, alpha[0], alpha[1]])
    
    def get_coords(self, theta1_0=np.pi, theta2_0=np.pi/2, t_end=10, dt=0.1):
        y0 = np.array([theta1_0, theta2_0, 0, 0])
        
        t_points = np.arange(0, t_end, dt)
        
        theta1_vals = []
        theta2_vals = []
        coord_vals = []
        y = y0.copy()
        
        for t in t_points:
            theta1, theta2, omega1, omega2 = y
            theta1_vals.append(theta1)
            theta2_vals.append(theta2)
            
            x1 = self.l1 * np.sin(theta1)
            y1 = -self.l1 * np.cos(theta1)
            
            x2 = x1 + self.l2 * np.sin(theta2)
            y2 = y1 - self.l2 * np.cos(theta2)
            
            coord_vals.append((x1, y1, x2, y2))
            
            k1 = self.find_derivatives(t, y)
            k2 = self.find_derivatives(t + dt/2, y + dt/2 * k1,)
            k3 = self.find_derivatives(t + dt/2, y + dt/2 * k2)
            k4 = self.find_derivatives(t + dt, y + dt * k3)
            
            y += dt * (k1 + 2*k2 + 2*k3 + k4) / 6

        return t_points, theta1_vals, theta2_vals, coord_vals
    

if __name__ == "__main__":


    pendulum = DoublePendulum(1, 1, 1, 1, 9.81)

    t, theta1, theta2, coords = pendulum.get_coords(
        theta1_0=np.pi/2,  # начальный угол 90°
        theta2_0=np.pi/2,  # начальный угол 90°
        t_end=10,          # время моделирования 10 сек
        dt=0.01            # шаг 0.01 сек
    )


    for i in range(len(coords)):
        x1, y1, x2, y2 = coords[i]
        print(f"t={i*0.01:.2f}c: M1({x1:.3f}, {y1:.3f}), M2({x2:.3f}, {y2:.3f})")
        time.sleep(0.01)