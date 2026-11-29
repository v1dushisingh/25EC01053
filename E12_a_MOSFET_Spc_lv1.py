import numpy as np
import matplotlib.pyplot as plt

# --------------------------------------------------
# GIVEN PARAMETERS
# --------------------------------------------------

tox = 10e-7          # oxide thickness = 10 nm = 10e-7 cm
NA = 1e16            # substrate doping (cm^-3)
QF = 1e12            # fixed charge density (cm^-2)
W = 4e-4             # W = 4 um = 4e-4 cm
L = 0.18e-4          # L = 0.18 um = 0.18e-4 cm
mu_n = 400           # electron mobility (cm^2/V.s)

phi_M = 4.1          # Aluminum gate work function (eV)

# --------------------------------------------------
# CONSTANTS
# --------------------------------------------------

q = 1.602e-19        # electron charge (C)
eps0 = 8.854e-14     # vacuum permittivity (F/cm)
eps_ox = 3.9 * eps0
eps_si = 11.7 * eps0

VT0 = 0.02585        # thermal voltage at 300 K (V)
ni = 1e10            # intrinsic carrier concentration (cm^-3)

chi_si = 4.05        # electron affinity of silicon (eV)
Eg = 1.12            # silicon bandgap (eV)

# --------------------------------------------------
# CALCULATE MOS PARAMETERS
# --------------------------------------------------

# Oxide capacitance per unit area
Cox = eps_ox / tox

# Fermi potential
phi_F = VT0 * np.log(NA / ni)

# Silicon work function
phi_S = chi_si + (Eg / 2) + phi_F

# Metal-semiconductor work-function difference
phi_MS = phi_M - phi_S

# Fixed charge in C/cm^2
Qf_charge = q * QF

# Flat-band voltage
VFB = phi_MS - Qf_charge / Cox

# Threshold voltage
VT = VFB + 2 * phi_F + np.sqrt(4 * eps_si * q * NA * phi_F) / Cox

# MOSFET gain factor
k = mu_n * Cox * (W / L)

# --------------------------------------------------
# DISPLAY CALCULATED VALUES
# --------------------------------------------------

print("Cox =", Cox, "F/cm^2")
print("phi_F =", phi_F, "V")
print("VFB =", VFB, "V")
print("VT =", VT, "V")
print("k =", k, "A/V^2")

# --------------------------------------------------
# VDS SWEEP
# --------------------------------------------------

VDS = np.linspace(0, 4, 401)

# --------------------------------------------------
# PLOT ID-VDS CURVES
# --------------------------------------------------

plt.figure(figsize=(8, 6))

for VGS in [1, 2, 3]:

    ID = np.zeros_like(VDS)

    # Overdrive voltage
    VOV = VGS - VT

    for i, vds in enumerate(VDS):

        if VOV <= 0:
            # MOSFET is OFF
            ID[i] = 0

        elif vds < VOV:
            # Linear / triode region
            ID[i] = k * (VOV * vds - (vds ** 2) / 2)

        else:
            # Saturation region
            ID[i] = 0.5 * k * VOV ** 2

    plt.plot(VDS, ID * 1000,
             label=f"VGS = {VGS} V")

# --------------------------------------------------
# GRAPH LABELS
# --------------------------------------------------

plt.xlabel("VDS (V)")
plt.ylabel("ID (mA)")
plt.title("SPICE Level 1: ID-VDS Characteristics")
plt.legend()
plt.grid(True)
plt.tight_layout()

# Save at 350 dpi
plt.savefig("ID_VDS_SPICE_Level1.png", dpi=350)

plt.show()
