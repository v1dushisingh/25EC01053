import numpy as np
import matplotlib.pyplot as plt

# --------------------------------------------------
# GIVEN PARAMETERS
# --------------------------------------------------

tox = 10e-7          # 10 nm in cm
NA = 1e16            # cm^-3
QF = 1e12            # cm^-2
W = 4e-4             # 4 um in cm
L = 0.18e-4          # 0.18 um in cm
mu_n = 400           # cm^2/(V.s)

phi_M = 4.1          # Aluminum gate work function (eV)

# Channel-length modulation
lambda_ = 0.1        # V^-1

# --------------------------------------------------
# CONSTANTS
# --------------------------------------------------

q = 1.602e-19
eps0 = 8.854e-14     # F/cm
eps_ox = 3.9 * eps0
eps_si = 11.7 * eps0

VT0 = 0.02585        # V
ni = 1e10            # cm^-3

chi_si = 4.05        # eV
Eg = 1.12            # eV

# --------------------------------------------------
# MOS PARAMETERS
# --------------------------------------------------

Cox = eps_ox / tox

phi_F = VT0 * np.log(NA / ni)

phi_S = chi_si + Eg/2 + phi_F

phi_MS = phi_M - phi_S

Qf_charge = q * QF

VFB = phi_MS - Qf_charge / Cox

VT = VFB + 2*phi_F + np.sqrt(4*eps_si*q*NA*phi_F)/Cox

k = mu_n * Cox * (W/L)

print("Cox =", Cox, "F/cm^2")
print("phi_F =", phi_F, "V")
print("VFB =", VFB, "V")
print("VT =", VT, "V")
print("k =", k, "A/V^2")
print("lambda =", lambda_, "V^-1")

# --------------------------------------------------
# VDS SWEEP
# --------------------------------------------------

VDS = np.linspace(0, 4, 401)

# --------------------------------------------------
# SPICE LEVEL 3
# --------------------------------------------------

plt.figure(figsize=(8, 6))

for VGS in [1, 2, 3]:

    ID = np.zeros_like(VDS)

    VOV = VGS - VT

    for i, vds in enumerate(VDS):

        if VOV <= 0:
            # Cutoff
            ID[i] = 0

        elif vds < VOV:
            # Linear / triode region
            ID[i] = (
                k * (VOV*vds - vds**2/2)
                * (1 + lambda_*vds)
            )

        else:
            # Saturation region
            ID[i] = (
                0.5 * k * VOV**2
                * (1 + lambda_*vds)
            )

    plt.plot(VDS, ID*1000, label=f"VGS = {VGS} V")

# --------------------------------------------------
# GRAPH
# --------------------------------------------------

plt.xlabel("VDS (V)")
plt.ylabel("ID (mA)")
plt.title("SPICE Level 3: ID-VDS Characteristics")
plt.legend()
plt.grid(True)
plt.tight_layout()

plt.savefig("ID_VDS_SPICE_Level3.png", dpi=350)

plt.show()
