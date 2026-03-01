import numpy as np
import matplotlib.pyplot as plt

# Step 1: Create time axis
t = np.linspace(0, 1, 1000)

# Step 2: Create clean sinusoidal signal
frequency = 5
clean_signal = np.sin(2 * np.pi * frequency * t)

# Step 3: Choose target SNR in dB
target_snr_db = 5   # Change this to -5, 5, or 10

# Step 4: Calculate signal power
signal_power = np.mean(clean_signal**2)

# Step 5: Convert SNR from dB to linear scale
target_snr_linear = 10**(target_snr_db / 10)

# Step 6: Calculate noise power
noise_power = signal_power / target_snr_linear

# Step 7: Generate noise
noise = np.random.normal(0, np.sqrt(noise_power), len(t))

# Step 8: Add noise to signal
noisy_signal = clean_signal + noise

# Step 9: Plot signals
plt.figure(figsize=(10,5))
plt.plot(t, clean_signal, label="Clean Signal")
plt.plot(t, noisy_signal, label="Noisy Signal")
plt.title(f"SNR = {target_snr_db} dB")
plt.xlabel("Time")
plt.ylabel("Amplitude")
plt.legend()
plt.show()
