import numpy as np
import matplotlib.pyplot as plt

print("Orbital Mechanics Simulator")

MU = 3.986004418e14  
R_E = 6378137.0      

def rk4_step(f, t, y, dt):
    k1 = f(t, y) * dt
    k2 = f(t + 0.5 * dt, y + 0.5 * k1) * dt
    k3 = f(t + 0.5 * dt, y + 0.5 * k2) * dt
    k4 = f(t + dt, y + k3) * dt

    return y + (k1 + 2*k2 + 2*k3 + k4) / 6.0
def orbit_dynamics_2d(t, y):
    x, y_pos, vx, vy = y
    r = np.sqrt(x**2 + y_pos**2)
    r3 = r**3
    ax = -MU * x / r3
    ay = -MU * y_pos / r3
    return np.array([vx, vy, ax, ay])

a_deg = float(input("Inserire angolo di lancio in gradi (es. 0 per orizzontale): "))
a_rad = np.radians(a_deg)

altitudine = 400000.0
r0 = R_E + altitudine

v_circolare = np.sqrt(MU / r0)
vx0 = v_circolare * -np.sin(a_rad)
vy0 = v_circolare * np.cos(a_rad)

y0 = np.array([r0, 0.0, vx0, vy0])
modello = orbit_dynamics_2d

dt = 10.0          
T_tot = 6000.0      
n_steps = int(T_tot / dt)

stati = np.zeros((n_steps, len(y0)))
stati[0] = y0

for i in range(1, n_steps):
    t_corrente = i * dt
    stati[i] = rk4_step(modello, t_corrente, stati[i-1], dt)

plt.style.use('dark_background')
fig = plt.figure(figsize=(10, 8))


ax = fig.add_subplot(111)
x_his2d, y_hist = stati[:,0], stati[:,1]
ax.plot(x_his2d, y_hist, color='cyan', linewidth=2, label='Traiettoria (RK4)')
terra = plt.Circle((0, 0), R_E, color='blue', alpha=0.4, label='Terra')
ax.add_patch(terra)

ax.set_aspect('equal') 
ax.set_xlabel('Asse X [m]')
ax.set_ylabel('Asse Y [m]')
ax.set_title(f'Simulazione Orbita LEO', fontsize=14, pad=20)
ax.legend()
plt.grid(color='gray', linestyle=':', alpha=0.5)
plt.show()