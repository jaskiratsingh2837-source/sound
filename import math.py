import math
import matplotlib.pyplot as plt
I0 = 1e-12  # Reference intensity

print("\n--- Sound Exposure & Crowd Distance Simulator ---\n")

power = float(input("Enter sound system power (in watts): "))
min_distance = float(input("Minimum distance from speaker (in meters): "))

print("\nDistance(m) | Intensity(W/m^2) | Decibel(dB) | Risk Level")
print("-" * 55)

distances = list(range(int(min_distance), 51))
intensities = []
decibels = []

for d in distances:
    intensity = power / (4 * math.pi * d ** 2)
    db = 10 * math.log10(intensity / I0)

    intensities.append(intensity)
    decibels.append(db)

    if db < 70:
        risk = "SAFE"
    elif db < 85:
        risk = "MODERATE"
    elif db < 100:
        risk = "DANGEROUS"
    else:
        risk = "EXTREME"

    print(f"{d:^11} | {intensity:^17.2e} | {db:^11.2f} | {risk}")

# Plot
plt.plot(distances, decibels)
plt.axhline(85, linestyle='--', label='Risk Threshold (85 dB)')
plt.axhline(100, linestyle='--', label='Danger Threshold (100 dB)')
plt.xlabel("Distance from Sound Source (m)")
plt.ylabel("Sound Level (dB)")
plt.title("Sound Exposure vs Crowd Distance")
plt.legend()
plt.grid()
plt.show()
# Zone counting for pie chart
safe = 0
moderate = 0
danger = 0

for db in decibels:
    if db < 70:
        safe += 1
    elif db < 85:
        moderate += 1
    else:
        danger += 1

labels = ['Safe Zone', 'Risk Zone', 'Danger Zone']
sizes = [safe, moderate, danger]

plt.figure()
plt.pie(sizes, labels=labels, autopct='%1.1f%%', startangle=140)
plt.title("Crowd Distribution Across Sound Safety Zones")
plt.show()