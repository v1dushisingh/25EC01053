import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

df = pd.read_csv("idvd.csv")

# Calculate and plot output conductance
plt.figure()

for vgs in df["V_GS (V)"].unique():

    data = df[df["V_GS (V)"] == vgs]

    vds = data["V_DS (V)"].values
    id_ = data["I_D (mA)"].values

    # gd = dID/dVDS at this fixed VGS
    gd = np.gradient(id_, vds)

    plt.plot(vds, gd, marker="o", label=f"VGS = {vgs} V")

plt.xlabel("VDS (V)")
plt.ylabel("gd (mS)")
plt.title("Output Conductance vs VDS")
plt.legend()
plt.grid(True)

plt.savefig("output_conductance.png", dpi=300)
plt.show()
