import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("idvd.csv")

for vgs in df["V_GS (V)"].unique():
    data = df[df["V_GS (V)"] == vgs]
    plt.plot(data["V_DS (V)"], data["I_D (mA)"],
             marker="o", label=f"VGS = {vgs} V")

plt.xlabel("VDS (V)")
plt.ylabel("ID (mA)")
plt.title("ID–VDS Characteristics")
plt.legend()
plt.grid(True)

plt.savefig("ID_VDS_curves.png", dpi=300)
plt.show()
