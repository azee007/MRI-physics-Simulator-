from dbm.ndbm import library
import math
import numpy as np
import matplotlib.pyplot as plt

# === Constants ===
gyromagnetic_ratio = 42.577
speed_of_light     = 299792458

# === Functions ===
def signal_decay(S0, T, T2):
    return S0 * math.exp(-T / T2)

def frequency_and_wavelength(field_strength):
    frequency_MHz = gyromagnetic_ratio * field_strength
    frequency_Hz  = frequency_MHz * 1e6
    wavelength    = speed_of_light / frequency_Hz
    print(f"  Frequency : {frequency_MHz:.3f} MHz")
    print(f"  Wavelength: {wavelength:.4f} m")

# === Frequencies ===
for field in [1.5, 3.0, 5.0, 7.0]:
    print(f"------ at {field}T ------")
    frequency_and_wavelength(field)

# === Tissue Data ===
tissues   = np.array(["fat", "muscle", "water", "CSF", "bone"])  # PLURAL
t2_values = np.array([80, 30, 90, 2000, 2])

# === T2 Filter — loop ===
print("\nTissues with T2 > 50ms (loop):")
for tissue, t2 in zip(tissues, t2_values):   # 'tissue' singular is safe now
    if t2 > 50:
        print(f"  {tissue:<10} -> {t2} ms")

""" === T2 Filter — NumPy mask ===
    math library cant perform multiple function on an array in a single time """
mask = t2_values > 50
print("\nTissues with T2 > 50ms (mask):")
print(tissues[mask])     
print(t2_values[mask])    

# === Signal Decay ===
print("\nSignal Decay:")
for t in [0, 50, 80, 100, 200]:
    print(f"  t={t:>3}ms → {signal_decay(100, t, 80):.1f}%")

# === NumPy Basics ===

time = np.linspace(0, 5000, 1000)
#print(f"\nTime points : {time}")
#print(f"Zeros       : {np.zeros(5)}")
#print(f"Ones x 100  : {np.ones(5) * 100}")

# ==== T1 TIME POINTS AND RECOVERY   ====

t1_values = np.linspace(0, 1000, 200)

def t1_recovery (S0, t, T1 ):
    Mz = S0 * (1 - np.exp(-t/T1))
    return Mz

# ===== TEST AT SPECIFIC POINT TIME =====

T1_muscle = 1400 
for t in [0, 700, 1400,2800, 5600, ]:
    Mz = t1_recovery(100, t, T1_muscle)
    print(f"  t={t:>4}ms → Mz={Mz:.1f}")

# ======= calculating full recovery curve for muscle =========

signal_muscle = t1_recovery(100, time, T1_muscle)
idx_T1 = np.argmin(np.abs(time - 1400))  
print(f"\nAt t = T1 = 1400ms:")
print(f"  Recovery = {signal_muscle[idx_T1]:.1f}%  (should be ~63.2%)")

#====== combining T1 & T2 effects ======

t1_values = np.array([240, 1400, 2500, 4000, 500])
mask = (t1_values < 1000) & (t2_values > 50)
print(tissues[mask])

# === Time Arrays ===
time_t2 = np.linspace(0, 500,  1000)   # for T2 decay
time_t1 = np.linspace(0, 5000, 1000)   # for T1 recovery

# === T2 Decay Curves ===
signal_fat    = 100 * np.exp(-time_t2 / 80)
signal_brain  = 100 * np.exp(-time_t2 / 90)
signal_CSF    = 100 * np.exp(-time_t2 / 2000)
signal_Fe3O4  = 100 * np.exp(-time_t2 / 20)    # your thesis!

# === T1 Recovery Curves ===
Mz_fat    = 100 * (1 - np.exp(-time_t1 / 240))
Mz_muscle = 100 * (1 - np.exp(-time_t1 / 1400))
Mz_CSF    = 100 * (1 - np.exp(-time_t1 / 4000))

# =============================================
# PLOT of T1 & T2 Curves
# =============================================
plt.figure(figsize=(14, 6))

# --- Left: T2 Decay ---
plt.subplot(1, 2, 1)
plt.plot(time_t2, signal_fat,   color="orange", linewidth=2,
         label="Fat (T2=80ms)")
plt.plot(time_t2, signal_brain, color="blue",   linewidth=2,
         label="Brain (T2=90ms)")
plt.plot(time_t2, signal_CSF,   color="green",  linewidth=2,
         label="CSF (T2=2000ms)")
plt.plot(time_t2, signal_Fe3O4, color="red",    linewidth=2,
         linestyle="--", label="Brain + Fe₃O₄ (T2=20ms)")
plt.axhline(y=36.8, color="gray", linestyle=":", linewidth=3,
            label="36.8% mark (1×T2)")
plt.xlabel("Time (ms)")
plt.ylabel("Signal (%)")
plt.title("T2 Signal Decay")
plt.legend(fontsize=9)
plt.grid(True, alpha=0.3)

# --- Right: T1 Recovery ---
plt.subplot(1, 2, 2)
plt.plot(time_t1, Mz_fat,    color="orange", linewidth=2,
         label="Fat (T1=240ms)")
plt.plot(time_t1, Mz_muscle, color="blue",   linewidth=2,
         label="Muscle (T1=1400ms)")
plt.plot(time_t1, Mz_CSF,    color="green",  linewidth=2,
         label="CSF (T1=4000ms)")
plt.axhline(y=63.2, color="gray", linestyle=":", linewidth=3,
            label="63.2% mark (1×T1)")
plt.xlabel("Time (ms)")
plt.ylabel("Magnetization (%)")
plt.title("T1 Magnetization Recovery")
plt.legend(fontsize=9)
plt.grid(True, alpha=0.3)

plt.suptitle("MRI Relaxation Curves — T1 & T2",
             fontsize=14, fontweight="bold")
plt.tight_layout()
#plt.savefig("mri_relaxation.png", dpi=150)
plt.show()

t = np.linspace(0, 1, 1000)
freq1 = 10 #Hz
freq2 = 30 #Hz
freq3 = 50 #Hz

signal= np.sin(2 * np.pi * freq1 * t) + np.sin(2 * np.pi * freq2 * t) + np.sin(2 * np.pi * freq3 * t)

spectrum = np.fft.fft(signal)
frequencies = np.fft.fftfreq(len(t), d=(t[1] - t[0]))


posmask = frequencies > 0
pos_frequencies = frequencies[posmask] 
pos_spectrum = np.abs(spectrum[posmask])

plt.figure(figsize=(12, 5))
plt.subplot(1, 2, 1)
plt.plot(t[:200], signal[:200], color="blue", linewidth=2) 
plt.xlabel("Time (s)")
plt.ylabel("Signal")
plt.title("Mixed Signal in Time Domain")   
plt.grid(True, alpha=0.3)

plt.subplot(1, 2, 2)
plt.plot(pos_frequencies, pos_spectrum, color="red", linewidth=2)
plt.xlabel("Frequency (Hz)")
plt.ylabel("Power")
plt.title("Frequency Spectrum")   
plt.grid(True, alpha=0.3)
plt.suptitle("Fourier Transform Separating  Mixed Signal", fontsize=10, fontweight="bold")
plt.axvline(x=10, color="green", linestyle="--", label="10 Hz component")
plt.axvline(x=30, color="orange", linestyle="--", label="30 Hz component")
plt.axvline(x=50, color="purple", linestyle="--", label="50 Hz component")
plt.legend()
plt.grid(True, alpha=0.3)

plt.suptitle("Fourier Transform — Separating Mixed Frequencies",
             fontsize=13, fontweight="bold")
plt.tight_layout()
#plt.savefig("fourier_1d.png", dpi=150)
plt.show()

patient = np.zeros((128, 128))


#====== outer region of brain ======
for x in range(128):
    for y in range(128):
        if (x - 64)**2 / 50**2 + (y - 64)**2 / 40**2 < 1:
            patient[x, y] = 1.0

#====== inner region of brain ======

for x in range(128):
    for y in range(128):
        if (x - 64)**2 / 15**2 + (y - 64)**2 / 10**2 < 1:
            patient[x, y] = 0.3
patient[45:55, 60:70] = 0.8

kspace = np.fft.fft2(patient)
kspace_shifted = np.fft.fftshift(kspace)

reconstructed = np.fft.ifft2(kspace)
reconstructed = np.abs(reconstructed)


plt.figure(figsize=(15, 5))

plt.subplot(1, 3, 1)
plt.imshow(patient, cmap="gray")
plt.title("Original Image \n Fake Patient")
plt.colorbar()
plt.axis("off")

plt.subplot(1, 3, 2)
plt.imshow(np.log(np.abs(kspace_shifted) + 1), cmap="hot")
plt.title("K-space \n MRI machine Collects This")
plt.colorbar()
plt.axis("off")

plt.subplot(1, 3, 3)
plt.imshow(reconstructed, cmap="gray")
plt.title("Reconstructed Image \n After Inverse FFT")
plt.colorbar()
plt.axis("off")

plt.suptitle("MRI Image Reconstruction — 2D Fourier Transform", 
             fontsize=14, fontweight="bold")
plt.tight_layout()
#plt.savefig("fourier_2d.png", dpi=150) 
plt.show()




