# 🧪 ChemiScope ADME

**Integrated Molecular, Physicochemical, ADME, Drug-Likeness and Medicinal Chemistry Analysis Platform**

ChemiScope ADME is a modular Streamlit cheminformatics application for education, undergraduate/postgraduate research, medicinal-chemistry screening and preliminary computational compound prioritization. It is **SwissADME-inspired in scope and presentation**, but is an independent application: it does not scrape SwissADME and does not relabel RDKit or approximate values as SwissADME models.

## Version 1.0 features

- Single-molecule SMILES validation and identity
- Canonical/isomeric SMILES, SMARTS, InChI/InChIKey, formula and structural counts
- High-quality RDKit 2D PNG/SVG
- RDKit ETKDGv3 3D conformer with MMFF94/UFF fallback and interactive py3Dmol viewer
- Core physicochemical descriptors and full RDKit descriptor table
- Wildman-Crippen/RDKit LogP and molar refractivity
- Delaney ESOL aqueous-solubility estimate
- Transparent GI/BBB physicochemical screening and Potts-Guy skin-permeability estimate
- Lipinski, Ghose, Veber, Egan and Muegge screens
- RDKit PAINS and Brenk alerts
- Lead-like screen and Ertl-Schuffenhauer synthetic-accessibility score when RDKit's contributed implementation is available
- Interactive bioavailability radar and BOILED-Egg-inspired visualization
- Batch CSV/TSV/TXT/SMI/XLSX/SDF analysis with invalid-row handling and duplicate detection
- 2–10 molecule comparison, Morgan fingerprints and Tanimoto similarity matrix
- CSV, Excel, JSON, PNG, SVG, MOL, SDF, PDB, HTML and PDF exports
- Reproducibility metadata: ChemiScope version, RDKit version, Python version and UTC analysis time
- Optional PubChem PUG REST enrichment only when explicitly requested
- CYP/P-gp architecture with **Model unavailable** handling; no dummy ML predictions

## Project structure

```text
chemiscope-adme/
├── app.py
├── config.py
├── requirements.txt
├── requirements-dev.txt
├── README.md
├── LICENSE
├── setup_windows.ps1
├── run_windows.bat
├── .streamlit/config.toml
├── pages/
│   ├── 1_🔬_Molecular_Analysis.py
│   ├── 2_📊_Batch_Analysis.py
│   ├── 3_⚖️_Compare_Molecules.py
│   ├── 4_📄_Reports.py
│   ├── 5_📚_Methods.py
│   └── 6_ℹ️_About.py
├── core/
│   ├── analysis.py
│   ├── validation.py
│   ├── standardization.py
│   ├── molecule.py
│   ├── descriptors.py
│   ├── physicochemical.py
│   ├── lipophilicity.py
│   ├── solubility.py
│   ├── pharmacokinetics.py
│   ├── druglikeness.py
│   ├── medicinal_chemistry.py
│   ├── interpretation.py
│   ├── pubchem.py
│   └── batch.py
├── structures/
│   ├── structure_2d.py
│   └── structure_3d.py
├── visualization/
│   ├── radar.py
│   ├── boiled_egg.py
│   └── comparison.py
├── reports/
│   ├── export.py
│   ├── html_report.py
│   └── pdf_report.py
├── models/
├── data/
├── assets/
└── tests/
```

## Scientific methods

### RDKit descriptors
Molecular formula, MW, exact MW, TPSA, HBA, HBD, rotatable bonds, ring counts, fraction Csp3, Crippen LogP/MR and advanced descriptors are calculated with RDKit.

### ESOL
ChemiScope uses the original published Delaney equation:

```text
LogS = 0.16 - 0.63*LogP - 0.0062*MW + 0.066*RB - 0.74*AP
```

where AP is aromatic heavy atoms divided by heavy atoms. Because the original paper used its own calculated logP/descriptor software, ChemiScope clearly states that RDKit Crippen LogP and RDKit rotatable-bond definitions are used as open implementation proxies.

### Drug-likeness and structural alerts
The UI reports individual criteria and violations for Lipinski, Ghose, Veber, Egan and Muegge screens. PAINS/Brenk alerts use RDKit FilterCatalog. These are screening heuristics, not evidence of clinical suitability or failure.

### 3D
3D geometry uses hydrogens + ETKDGv3 embedding, followed by MMFF94 when parameters are available and UFF otherwise. The result is a computational conformer, not an experimentally measured structure.

### ADME
Version 1.0 includes transparent rule-derived GI/BBB screens and the Potts-Guy skin-permeability relationship. The BOILED-Egg figure is explicitly **BOILED-Egg-inspired** and uses Crippen LogP rather than claiming exact SwissADME WLOGP/contours.

CYP1A2, CYP2C19, CYP2C9, CYP2D6, CYP3A4 and P-gp are not fabricated. The app shows `Model unavailable` until validated endpoint-specific model files and metadata are added.

## Local installation — Windows

### 1. Install prerequisites
Install:

- **Git**
- **Python 3.12 (64-bit)**
- A code editor such as VS Code (optional)

During Python installation, enabling **Add Python to PATH** is helpful.

### 2. Clone or unzip the project

```powershell
git clone https://github.com/YOUR-USERNAME/chemiscope-adme.git
cd chemiscope-adme
```

If you downloaded the ZIP instead, extract it and open PowerShell inside the extracted `chemiscope-adme` folder.

### 3. Create a virtual environment

```powershell
py -3.12 -m venv .venv
```

If `py` is unavailable:

```powershell
python -m venv .venv
```

**Do not create `/venv` at the filesystem root.** Use `.venv` inside the project directory; this avoids Windows/Linux permission problems like `Permission denied: '/venv'`.

### 4. Activate it

PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Command Prompt:

```bat
.venv\Scripts\activate.bat
```

If PowerShell blocks activation for the current session:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```powershell
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

### 6. Start the app

```powershell
python -m streamlit run app.py
```

or, after activation:

```powershell
streamlit run app.py
```

Open the local URL shown in the terminal, normally `http://localhost:8501`.

### Important Streamlit command correction

Do **not** run:

```text
.streamlit run app.py
```

`.streamlit` is the configuration directory. If `streamlit` is “not recognized,” activate `.venv` or use:

```powershell
python -m streamlit run app.py
```

## Quick automated Windows setup

From PowerShell in the project folder:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\setup_windows.ps1
python -m streamlit run app.py
```

## Run tests

```powershell
python -m pip install -r requirements-dev.txt
pytest -q
```

## Upload to GitHub

### Option A — Git command line

1. Create a new **empty** repository on GitHub named `chemiscope-adme`. Do not add a README/license there because this project already includes them.
2. In PowerShell inside the project directory:

```powershell
git init
git add .
git commit -m "Initial ChemiScope ADME v1.0"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/chemiscope-adme.git
git push -u origin main
```

If Git asks you to authenticate, use GitHub's browser/device login or a personal access token according to your Git configuration. Do not put passwords or tokens in source files.

### Option B — GitHub Desktop

1. Open GitHub Desktop.
2. **File → Add local repository** and select the `chemiscope-adme` folder.
3. If prompted, create the repository there.
4. Commit all files with message `Initial ChemiScope ADME v1.0`.
5. Click **Publish repository**.
6. Keep it public if you want to deploy it on a public Community Cloud workflow, or choose repository visibility according to your Streamlit/GitHub access setup.

## Deploy to Streamlit Community Cloud

1. Push the complete repository to GitHub.
2. Sign in to Streamlit Community Cloud using your GitHub account.
3. Create a new app/deployment.
4. Select your GitHub repository: `YOUR-USERNAME/chemiscope-adme`.
5. Select branch: `main`.
6. Entrypoint/main file: `app.py`.
7. Open **Advanced settings** and choose **Python 3.12**.
8. No secrets are required for the core app. PubChem uses public HTTPS requests.
9. Click **Deploy**.

Community Cloud installs the Python dependencies from the root `requirements.txt`. Keep imports, data files and model paths repository-relative as implemented here; do not add local `C:\...` paths.

## Updating the deployed app

After editing locally:

```powershell
git add .
git commit -m "Describe your update"
git push
```

Streamlit Community Cloud normally rebuilds/restarts from the updated repository. If you change the selected Python version, use the deployment's settings/redeploy flow rather than trying to change the running interpreter from code.

## Troubleshooting

### `streamlit is not recognized`

```powershell
.\.venv\Scripts\Activate.ps1
python -m streamlit run app.py
```

### `Permission denied: '/venv'`
Create the environment in the project, not in the filesystem root:

```powershell
py -3.12 -m venv .venv
```

### RDKit installation fails
Confirm that you are using 64-bit Python 3.12 and a recent pip:

```powershell
python --version
python -m pip install --upgrade pip
python -m pip install rdkit
```

Then reinstall the project requirements.

### 3D viewer does not appear
Confirm `py3Dmol` is installed and JavaScript is allowed in your browser. The MOL/SDF/PDB downloads remain generated by RDKit even if browser rendering is blocked.

### PubChem unavailable
This does not break core analysis. PubChem enrichment is optional and network-dependent.

## References

- Delaney JS. ESOL: Estimating Aqueous Solubility Directly from Molecular Structure. *J Chem Inf Comput Sci.* 2004. DOI: `10.1021/ci034243x`.
- Ghose AK, Viswanadhan VN, Wendoloski JJ. A knowledge-based approach in designing combinatorial or medicinal chemistry libraries for drug discovery. *J Comb Chem.* 1999. DOI: `10.1021/cc9800071`.
- Veber DF et al. Molecular properties that influence the oral bioavailability of drug candidates. *J Med Chem.* 2002. DOI: `10.1021/jm020017n`.
- Daina A, Zoete V. A BOILED-Egg To Predict Gastrointestinal Absorption and Brain Penetration of Small Molecules. *ChemMedChem.* 2016. DOI: `10.1002/cmdc.201600182`.
- Potts RO, Guy RH. Predicting Skin Permeability. *Pharm Res.* 1992. DOI: `10.1023/A:1015810312465`.
- Ertl P, Schuffenhauer A. Estimation of synthetic accessibility score of drug-like molecules based on molecular complexity and fragment contributions. *J Cheminform.* 2009. DOI: `10.1186/1758-2946-1-8`.

## Limitations

- Drug-likeness rules are heuristic filters and do not predict efficacy, toxicity or approval.
- ESOL is an empirical structure-based solubility estimate, not a pH-resolved experimental solubility measurement.
- The GI/BBB classification and plotted regions are simple ChemiScope screening guides, not an exact reproduction of SwissADME.
- No CYP or P-gp endpoint is predicted without a separately validated model.
- 3D conformers are computational estimates and may not correspond to bound or experimentally observed conformations.
- PAINS/Brenk alerts require expert interpretation.

## Privacy and security

Core molecular calculations run in the application process. Uploaded files are parsed as data and are not executed. The app does not send molecules to external services by default. Optional PubChem enrichment sends the requested identifier to PubChem only after explicit user action.

## Disclaimer

This application provides computational estimates intended for research and educational purposes. Predictions should not be interpreted as experimentally confirmed pharmacokinetic, toxicological, therapeutic or clinical properties. Results should be validated using appropriate experimental and/or clinical methods before decision-making.

## License
MIT. See `LICENSE`.
