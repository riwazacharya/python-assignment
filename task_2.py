import numpy as np
import matplotlib.pyplot as plt

# Time axis
fs = 1000
t = np.arange(0, 1, 1/fs)

# Sinusoidal signal
f = 5
signal = np.sin(2 * np.pi * f * t)

# Power of signal
power = np.mean(signal**2)

print("Signal Power:", power)

# Plot
plt.plot(t, signal)
plt.title("Sinusoidal Signal")
plt.xlabel("Time")
plt.ylabel("Amplitude")
plt.show()
