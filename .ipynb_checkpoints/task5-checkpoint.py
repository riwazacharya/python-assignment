from scipy.io import wavfile
import numpy as np

# Change this to test different files
AudioName = "input.wav"

# Try: 30, 10, 0
target_snr_db = 10  

# Read audio
fs, data = wavfile.read(AudioName)

# Convert to float
data = data.astype(np.float64)

# Calculate signal power
signal_power = np.mean(data ** 2)

# Convert power to dB
signal_power_db = 10 * np.log10(signal_power)

# Calculate noise power
noise_power_db = signal_power_db - target_snr_db
noise_power = 10 ** (noise_power_db / 10)

# Generate noise
noise = np.random.normal(0, np.sqrt(noise_power), len(data))

# Add noise
noisy_audio = data + noise

# Normalize before saving
noisy_audio = noisy_audio / np.max(np.abs(noisy_audio))
noisy_audio = (noisy_audio * 32767).astype(np.int16)

# Save new file
output_name = f"noisy_{target_snr_db}dB.wav"
wavfile.write(output_name, fs, noisy_audio)

print("File saved as:", output_name)

