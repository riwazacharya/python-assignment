import numpy as np
import matplotlib.pyplot as plt
from scipy.io import wavfile

# Step 1: Read audio file
sample_rate, audio_data = wavfile.read("input.wav")

# Step 2: Print basic information
print("Sample Rate:", sample_rate)
print("Audio Shape:", audio_data.shape)

# Step 3: Create time axis
duration = len(audio_data) / sample_rate
time = np.linspace(0, duration, len(audio_data))

# Step 4: Plot waveform
plt.figure(figsize=(10,5))
plt.plot(time, audio_data)
plt.title("Waveform of input.wav")
plt.xlabel("Time (seconds)")
plt.ylabel("Amplitude")
plt.show()



