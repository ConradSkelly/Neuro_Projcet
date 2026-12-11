import numpy as np
import matplotlib.pyplot as plt
"""
simulates and graphs the spiking of a LIF neuron given inputed variables 
"""
u_rest = 0
tao = 10
u_SS = 20
threshold = 15
simulation_length = 100
time_array = np.array([1,0.1,0.01,0.001])

for dt in time_array:
    x = np.array([0])
    y = np.array([0])
    u = 0
    simulation_time = 0
    while simulation_time < simulation_length:
        u = u + (dt/tao)*(u_SS - u)
        simulation_time += dt
        x = np.append(x, simulation_time)
        y = np.append(y, u)
        if u >= threshold:
            u = u_rest
            x = np.append(x,simulation_time)
            y = np.append(y, u)

    fig, ax = plt.subplots()

    ax.plot(x,y, color='blue', linestyle = '-', linewidth=2, label="neuron potential vs time")
    ax.set_title("Neuron Potential VS Time")
    ax.set_xlabel("time")
    ax.set_ylabel("potential")
    ax.grid(True)
    ax.axhline(threshold, color='green', linestyle=":", label='Threshold Value')
    ax.axhline(0, color='none', label=f"step value is {dt}")
    ax.legend()

    plt.show()