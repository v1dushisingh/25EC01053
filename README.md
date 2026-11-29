VSCODE_GIT_GITHUB_PYTHON

# Laboratory Exercises

**Name:** Vidushi Singh
**Roll Number:** 25EC01053
**Branch:** Electronics and Communication Engineering

## E1. Setup
```text
Python : 3.10.12
numpy : 2.2.6
pandas : 2.3.3
matplotlib: 3.10.9
```

## E2. First Repository
The Git repository was initialized, and changes were tracked through successive commits.
Git Commit History:
```
* b413cd0 (HEAD -> master, origin/master) Bdat date added
* 9239884 Add date of birth
*   b7338e9 Merge branch 'conflict_branch'
|\  
| * ba46a2c (conflict_branch) Y label change
* | 046ec4b Y label change
|/  
*   4381db9 Merge branch 'branch_change'
|\  
| * 98cce81 (branch_change) Add Roll no.
* | 296cdcc Update README
|/  
* 6a86613 Change numpy print statement
* 3f2cf8f Change Python print statement
* a7c5d72 Initial commit
```

## E3. Branching
<img width="822" height="439" alt="image" src="https://github.com/user-attachments/assets/2d6c5d8d-b56c-4a00-b35e-bc143a97eca7" />


## E4. Merge Conflict
A merge conflict was deliberately created by modifying the same axis-label line in two different branches. I resolved the conflict by retaining the version with the appropriate axis labels for the test plot, as it was more suitable for the purpose of verifying the plotting setup.

## E5. GitHub
The repository was cloned into a different folder, a DOB print statement was committed and pushed to GitHub, and the changes were pulled back into the original folder, successfully completing the round trip (Commit hash: b413cd0).

## E6. Reading Data
The TCAD-like (I_D-V_{DS}) sweep dataset provided through Google Classroom was loaded using Pandas, and df.columns, df.shape, and df.describe() were used to examine its structure and statistical properties.

## E7. Output Characteristics
<img width="1920" height="1440" alt="output_Characteristics" src="https://github.com/user-attachments/assets/62effdb4-6304-456d-bb0b-fc44b4c29911" />


## E8. Output Conductance
\[
V_{GS}=5V
\]
\[
g_d \approx 0.68\text{ mS}
\]
\[
\boxed{r_o\approx1.47\text{ k}\Omega}
\]
<img width="1920" height="1440" alt="output_conductance" src="https://github.com/user-attachments/assets/08c32e27-386d-43a8-880f-8e201d15709e" />


## E9. Transconductance
<img width="1200" height="500" alt="Transconductance" src="https://github.com/user-attachments/assets/1158b927-7c1a-4b69-bdcd-797083dc1af4" />


## E10. Threshold Voltage Extraction
xtrapolated x-intercept: \(V_{GS0}=1.447\text{ V}\)
Extracted threshold voltage: \({V_T=1.397\text{ V}})
<img width="2400" height="1500" alt="vt_extraction" src="https://github.com/user-attachments/assets/1007fad2-19e9-4629-a0e6-6768f172a6fb" />


## E11. Diode Characteristics
<img width="2800" height="1750" alt="diode_iv_characteristics" src="https://github.com/user-attachments/assets/8f620470-ed25-4961-bc6e-8f42a06ce11f" />


## E12. MOSFET ID-VDS Using Equations
### a) SPICE Level 1
<img width="2800" height="2100" alt="ID_VDS_SPICE_Level1" src="https://github.com/user-attachments/assets/62708542-5c8f-42b9-bde7-751245142525" />

### b) SPICE Level 3
<img width="2800" height="2100" alt="ID_VDS_SPICE_Level3" src="https://github.com/user-attachments/assets/b3fa9b69-13be-4d97-90ae-6ea7510383e5" />


## How to Run the Scripts
Run all scripts from the repository root folder so the data in `E6_Electrical Data/` is found.

**Requirements:** Python 3.10, numpy, pandas, matplotlib

```
pip install numpy pandas matplotlib
```

| Exercise | Command | Output |
|----------|---------|--------|
| E1 Setup | `python check_setup.py` | Prints package versions |
| E7 Output characteristics | `python E7_Output_Characteristics.py` | `<E7 png name>` (300 dpi) |
| E8 Output conductance | `python E8_Output_Conductance.py` | `<E8 png name>` |
| E9 Transconductance | `python E9_Transconductance.py` | `<E9 png name>` |
| E10 Threshold extraction | `python E10_Threshold_Extraction.py` | `<E10 png name>` |
| E11 Diode characteristics | `python E11_Diode_Char.py` | `<E11 png name>` (350 dpi) |
| E12a SPICE Level 1 | `python E12_a_MOSFET_Spc_lv1.py` | `<E12a png name>` (350 dpi) |
| E12b SPICE Level 3 | `python E12_b_MOSFET_Spc_lv3.py` | `<E12b png name>` (350 dpi) |

## Repository Structure

```
25EC01053/
├── E6_Electrical Data/        # datasets from Google Classroom
│   ├── E6_read_data.py
│   ├── Diode_IV_Temperature.csv           
│   ├── MOSFET_ID_VDS.csv           
│   └── MOSFET_ID_VGS.csv           
├── E7_Output_Characteristics.py
├── E8_Output_Conductance.py
├── E9_Transconductance.py
├── E10_Threshold_Extraction.py
├── E11_Diode_Char.py
├── E12_a_MOSFET_Spc_lv1.py
├── E12_b_MOSFET_Spc_lv3.py
├── check_setup.py
├── .gitignore
└── README.md
```
