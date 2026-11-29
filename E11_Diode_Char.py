import pandas as pd
import matplotlib.pyplot as plt

# 1. Load dataset
df = pd.read_csv('Diode_IV_Temperature.csv')

# 2. Plot setup
plt.figure(figsize=(8, 5))

# 3. Plot I-V curve for each ambient temperature
for temp, group in df.groupby('T (C)'):
    plt.plot(group['V (V)'], group['I (mA)'], label=f'T = {temp}°C', linewidth=1.8)

# 4. Labeling and styling required by E11
plt.title('Diode I–V Characteristics at Different Ambient Temperatures', fontsize=12)
plt.xlabel('Voltage, V (V)', fontsize=10)
plt.ylabel('Current, I (mA)', fontsize=10)
plt.grid(True, linestyle='--', alpha=0.6)
plt.legend(title='Temperature')
plt.tight_layout()

# 5. Save at 350 DPI as requested
plt.savefig('diode_iv_characteristics.png', dpi=350)
plt.show()
