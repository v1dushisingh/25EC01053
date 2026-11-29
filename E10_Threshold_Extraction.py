import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# 1. Load the dataset
df = pd.read_csv('MOSFET_ID_VGS.csv')

# 2. Filter for low V_DS (linear region, e.g., V_DS = 0.1 V)
df_lin = df[df['V_DS (V)'] == 0.1]

# 3. Select data points above threshold (linear section of I_D vs V_GS)
df_fit = df_lin[df_lin['V_GS (V)'] >= 2.0]
v_gs = df_fit['V_GS (V)'].values
i_d = df_fit['I_D (mA)'].values

# 4. Perform linear fit: I_D = m * V_GS + c
m, c = np.polyfit(v_gs, i_d, 1)

# 5. Extract x-intercept (where I_D = 0) and calculate V_T
v_ds = 0.1
v_gs0 = -c / m            # Extrapolated voltage intercept
v_t = v_gs0 - (v_ds / 2)  # Adjusted threshold voltage

print(f"Slope (m): {m:.4f}")
print(f"Intercept (c): {c:.4f}")
print(f"Extrapolated x-intercept (V_GS0): {v_gs0:.3f} V")
print(f"Extracted Threshold Voltage (V_T): {v_t:.3f} V")

# 6. Plotting
plt.figure(figsize=(8, 5))
plt.plot(df_lin['V_GS (V)'], df_lin['I_D (mA)'], 'bo-', label=r'Data ($V_{DS} = 0.1\text{ V}$)')

# Extrapolation line
v_line = np.linspace(1.0, 5.0, 100)
i_line = m * v_line + c
plt.plot(v_line, i_line, 'r--', label=f'Linear Fit: $I_D = {m:.2f}V_{{GS}} {c:+.2f}$')

# Highlight extrapolation point
plt.plot(v_gs0, 0, 'go', markersize=8, label=f'$V_{{GS0}} = {v_gs0:.2f}\\text{{ V}}$')
plt.axhline(0, color='gray', linestyle=':', linewidth=0.8)

plt.title('Threshold Voltage ($V_T$) Extraction via Linear Extrapolation')
plt.xlabel('$V_{GS}$ (V)')
plt.ylabel('$I_D$ (mA)')
plt.grid(True, linestyle='--', alpha=0.6)
plt.legend()
plt.tight_layout()
plt.savefig('vt_extraction.png', dpi=300)
plt.show()
