import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

df = pd.read_csv("MOSFET_ID_VGS.csv")

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))

for vds in df["V_DS (V)"].unique():

    data = df[df["V_DS (V)"] == vds]

    vgs = data["V_GS (V)"].values
    ID = data["I_D (mA)"].values

    # ID vs VGS
    ax1.plot(vgs, ID, marker="o", label=f"VDS = {vds} V")

    # gm = dID/dVGS
    gm = np.gradient(ID, vgs)

    ax2.plot(vgs, gm, marker="o", label=f"VDS = {vds} V")

    # Find and mark peak gm
    peak_index = np.argmax(gm)
    peak_gm = gm[peak_index]
    peak_vgs = vgs[peak_index]

    ax2.plot(peak_vgs, peak_gm, "ko")

    ax2.annotate(
        f"Peak = {peak_gm:.2f} mS\nVGS = {peak_vgs:.1f} V",
        (peak_vgs, peak_gm)
    )

ax1.set_xlabel("VGS (V)")
ax1.set_ylabel("ID (mA)")
ax1.set_title("ID vs VGS")
ax1.grid(True)
ax1.legend()

ax2.set_xlabel("VGS (V)")
ax2.set_ylabel("gm (mS)")
ax2.set_title("Transconductance vs VGS")
ax2.grid(True)
ax2.legend()

plt.tight_layout()
plt.show()
