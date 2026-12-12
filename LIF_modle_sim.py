import numpy as np
import matplotlib.pyplot as plt
from datetime import datetime
import os
"""
simulates and graphs the spiking of a LIF neuron given inputed variables 
"""
def simulation_variables():
    sim_vars = {
    "u_rst" : 0,
    "tau" : 10,
    "u_SS" : 20,
    "threshold" : 15,
    "sim_length" : 100,
    "step": 1
    }
    return sim_vars

def Simulate_Euler(
        u_rst: float,
        tau: float,
        u_SS: float,
        threshold: float,
        sim_length: float,
        step: float
        ):
    container = []
    x = [0]
    y = [0]
    ctp = []
    sim_time = 0
    u = 0
    while sim_time < sim_length:
        u = u + (step/tau)*(u_SS - u)
        sim_time += step
        x.append(sim_time)
        y.append(u)
        if u >= threshold:
            u = u_rst
            x.append(sim_time)
            y.append(u)
            ctp.append(sim_time)

    container.append(np.array(x))
    container.append(np.array(y))
    container.append(np.array(ctp))
    return container

def make_graph(
        x : np.array, 
        y : np.array,
        threshold : float,
        step : float
        ):

    fig, ax = plt.subplots()  
    ax.plot(x,y, color='blue', linestyle = '-', linewidth=2, label="neuron potential vs time")
    ax.set_title("Neuron Potential VS Time")
    ax.set_xlabel("time")
    ax.set_ylabel("potential")
    ax.grid(True)
    ax.axhline(threshold, color='green', linestyle=":", label='Threshold Value')
    ax.axhline(0, color='none', label=f"step value is {step}")
    ax.legend()

    plt.show()

    save_file = input("do you want to save this graph (y/n): ")
    while save_file != "y" and save_file != "n":
        save_file = input("please give a y or n answer: ")
    if save_file == "y":
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S") # uses your time so that it does not overwrite the png whenever you run the program. 
        path = os.path.join("media", f"sim_output_{timestamp}.png")
        fig.savefig(path, dpi=300, bbox_inches="tight")
    else:
        return # although this does nothing I wanted to make a specific no condition to ensure that the graph is not getting saved because the user does not want it to and not because of a typo or misinput.
    
def main():
    sim_output = []
    sim_vars = simulation_variables()
    sim_output = Simulate_Euler(**sim_vars)
    make_graph(sim_output[0], sim_output[1], sim_vars["threshold"], sim_vars["step"])
    print(f"average time between spikes: {np.mean(np.diff(sim_output[2]))}")

if __name__ == "__main__":
    main()