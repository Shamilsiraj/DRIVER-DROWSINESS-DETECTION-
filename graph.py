import matplotlib.pyplot as plt
import datetime

def plot_drowsiness(timestamps):
    y = [1 for _ in timestamps]
    plt.plot(timestamps, y, 'ro')
    plt.title('Drowsiness Events Over Time')
    plt.xlabel('Time')
    plt.ylabel('Drowsiness Detected')
    plt.show()
