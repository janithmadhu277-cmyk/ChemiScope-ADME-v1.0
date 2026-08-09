# MASTER DEVELOPMENT PROMPT

## Build a Complete Streamlit Cheminformatics, Molecular Descriptor, ADME and Drug-Likeness Analysis Platform

Act as a senior **cheminformatics software engineer, computational chemist, medicinal chemist, ADMET scientist, Python developer, machine-learning engineer, RDKit expert, Streamlit UI/UX developer, GitHub architect and scientific software validation specialist**.

I want you to design and develop a complete, professional, research-oriented cheminformatics web application using:

- Python
- Streamlit
- RDKit
- Pandas
- NumPy
- SciPy where necessary
- Scikit-learn
- Joblib
- Plotly
- Matplotlib where necessary
- py3Dmol / 3Dmol.js-compatible Streamlit component
- PubChemPy or PubChem PUG REST where appropriate
- Pillow
- Requests
- OpenPyXL
- ReportLab or another suitable PDF reporting library

The complete source code must be stored in **GitHub** and should be deployable using **Streamlit Community Cloud**.

---

# 1. SOFTWARE PURPOSE

Develop a user-friendly cheminformatics application in which a researcher can enter a **SMILES string** and immediately obtain a comprehensive molecular analysis.

Example input:

```
CC(=O)OC1=CC=CC=C1C(=O)O

```

The system should automatically:

1. Validate the SMILES.
2. Generate the molecule.
3. Standardize/canonicalize the structure where appropriate.
4. Generate canonical SMILES.
5. Generate isomeric SMILES.
6. Generate InChI.
7. Generate InChIKey.
8. Calculate molecular formula.
9. Generate a high-quality 2D chemical structure.
10. Generate an interactive 3D molecular structure.
11. Calculate molecular descriptors.
12. Calculate physicochemical properties.
13. Estimate lipophilicity.
14. Estimate aqueous solubility.
15. Predict relevant ADME/pharmacokinetic properties.
16. Evaluate drug-likeness.
17. Detect medicinal-chemistry structural alerts.
18. Generate a Bioavailability Radar.
19. Generate a BOILED-Egg-style visualization.
20. Produce automatic scientific interpretations.
21. Compare multiple compounds.
22. Perform batch analysis.
23. Export results.
24. Generate a complete scientific report.

The software should be scientifically inspired by tools such as SwissADME but must remain an **independent application**.

Do not scrape SwissADME.

Do not state that predictions are "SwissADME results" unless the exact SwissADME model has genuinely been reproduced.

Use wording such as:

> SwissADME-inspired physicochemical, drug-likeness and ADME analysis.

---

# 2. APPLICATION NAME

Use a professional working name such as:

## ChemiScope ADME

Subtitle:

**Integrated Molecular, Physicochemical, ADME, Drug-Likeness and Medicinal Chemistry Analysis Platform**

The architecture must allow the name to be changed easily from one configuration file.

---

# 3. USER EXPERIENCE REQUIREMENT

The interface must be exceptionally user-friendly.

The application is intended for:

- Undergraduate researchers
- Postgraduate researchers
- Pharmacy students
- Medicinal chemists
- Computational chemistry students
- Drug-discovery researchers
- Cheminformatics researchers

A user who has never used RDKit should still be able to understand the output.

Avoid showing only raw numbers.

Whenever scientifically appropriate, provide:

- Property name
- Calculated/predicted value
- Unit
- Suggested/reference range
- Status
- Interpretation
- Method used

Example:

```
Molecular Weight
180.16 g/mol

Reference:
Common oral drug-like range ≤500 g/mol

Status:
PASS

Interpretation:
The molecular weight is within the range commonly associated with orally active drug-like molecules.

```

Do not imply that simple threshold ranges prove clinical suitability.

---

# 4. STREAMLIT APPLICATION NAVIGATION

Design the sidebar approximately as follows:

```
🧪 ChemiScope ADME

🏠 Home

🔬 Molecular Analysis
   ├── Input & Identity
   ├── 2D Structure
   ├── 3D Structure
   ├── Physicochemical Properties
   ├── Lipophilicity
   ├── Water Solubility
   ├── Pharmacokinetics
   ├── Drug-Likeness
   ├── Medicinal Chemistry
   ├── Bioavailability Radar
   └── BOILED-Egg

📊 Batch Analysis

⚖️ Compare Molecules

📄 Report Generator

📚 Methods & References

ℹ️ About

```

A tab-based layout inside Single Molecule Analysis is also acceptable if it improves usability.

---

# 5. HOME PAGE

Create a professional landing page.

Include:

- Application name
- Short explanation
- SMILES input box
- Example molecules
- "Analyze Molecule" button
- Feature cards
- Safety/scientific disclaimer
- Supported input formats
- Quick-start instructions

Example molecules could include:

```
Aspirin
CC(=O)OC1=CC=CC=C1C(=O)O

Ibuprofen
CC(C)CC1=CC=C(C=C1)C(C)C(=O)O

Caffeine
CN1C=NC2=C1C(=O)N(C(=O)N2C)C

Paracetamol
CC(=O)NC1=CC=C(C=C1)O

```

Allow users to load an example with one click.

---

# 6. INPUT SYSTEM

Support:

## Single molecule

- SMILES
- Molecule name
- Optional compound ID

## Multiple molecules

Allow multiline input:

```
Aspirin    CC(=O)OC1=CC=CC=C1C(=O)O
Ibuprofen  CC(C)CC1=CC=C(C=C1)C(C)C(=O)O

```

## File upload

Support:

- CSV
- TSV
- TXT
- SMI
- SDF
- MOL where practical
- Excel XLSX

Allow the user to map columns such as:

```
Compound Name
SMILES
Compound ID

```

---

# 7. SMILES VALIDATION

Implement robust validation.

Use:

```
Chem.MolFromSmiles()

```

When invalid:

- Never crash.
- Show a clear Streamlit error.
- Explain that the SMILES could not be parsed.
- Highlight the input.
- Allow correction.

For valid molecules show:

```
✓ Valid molecular structure

```

Also detect situations such as:

- Empty SMILES
- Invalid valence
- Unsupported fragments
- Multi-component structures
- Salts
- Disconnected components
- Very large molecules
- Metals
- Unusual formal charges

Do not silently alter structures.

If standardization is performed, display both:

```
Original structure
Standardized structure

```

---

# 8. MOLECULAR IDENTITY

Calculate/display:

- Input SMILES
- Canonical SMILES
- Isomeric SMILES
- SMARTS
- InChI
- InChIKey
- Molecular Formula
- Molecular Weight
- Exact Molecular Weight
- Monoisotopic mass where appropriate
- Formal Charge
- Number of atoms
- Number of heavy atoms
- Number of heteroatoms
- Carbon count
- Number of bonds
- Ring count
- Aromatic ring count
- Aliphatic ring count
- Fraction Csp3
- Number of stereocenters
- Number of unspecified stereocenters if possible

Include copy buttons where useful.

---

# 9. OPTIONAL PUBCHEM ENRICHMENT

If the user provides a compound name or if an InChIKey can be queried, optionally obtain publicly available PubChem information.

Possible fields:

- PubChem CID
- IUPAC name
- Synonyms
- Canonical SMILES
- Isomeric SMILES

This should be optional because internet access may not always be available.

The core analysis must continue even when PubChem is unavailable.

Do not make PubChem a required dependency for molecular analysis.

---

# 10. 2D MOLECULAR STRUCTURE

Generate a high-quality 2D depiction using RDKit.

Requirements:

- Clear bond lines
- Correct stereochemistry
- Atom labels
- Suitable image resolution
- White/light background
- Responsive size
- Professional chemical drawing appearance

Provide:

```
Download 2D Structure as PNG
Download 2D Structure as SVG

```

Where possible.

Allow optional:

- Atom indices
- Highlight heteroatoms
- Highlight rings
- Highlight substructure
- Display stereochemistry

---

# 11. INTERACTIVE 3D MOLECULAR STRUCTURE

This is a mandatory major feature.

Generate the 3D conformer using RDKit.

Recommended procedure:

1. Add hydrogens.
2. Generate a conformer using ETKDG.
3. Attempt MMFF94 optimization.
4. If MMFF parameters are unavailable, attempt UFF optimization.
5. Generate MolBlock/PDB block.
6. Render using py3Dmol or another browser-compatible molecular viewer.

Use an algorithm similar to:

```
mol3d = Chem.AddHs(mol)

params = AllChem.ETKDGv3()
AllChem.EmbedMolecule(mol3d, params)

if AllChem.MMFFHasAllMoleculeParams(mol3d):
    AllChem.MMFFOptimizeMolecule(mol3d)
else:
    AllChem.UFFOptimizeMolecule(mol3d)

```

The 3D viewer should support:

- Rotate
- Zoom
- Pan
- Full-screen if practical

Representation options:

```
Stick
Ball and Stick
Sphere
Line

```

Optional features:

- Show/Hide hydrogens
- Atom labels
- Background selector
- Surface rendering
- Van der Waals representation

Display:

```
3D conformer generated computationally.

Geometry is an estimated low-energy conformer and should not be interpreted as an experimentally determined structure.

```

Provide downloads where practical:

```
MOL
SDF
PDB

```

---

# 12. PHYSICOCHEMICAL PROPERTIES

Create a dedicated analysis section.

Calculate at minimum:

- Molecular Formula
- Molecular Weight
- Exact Molecular Weight
- Heavy Atom Count
- Heteroatom Count
- Carbon Count
- Aromatic Heavy Atom Count
- Fraction Csp3
- Rotatable Bonds
- H-Bond Acceptors
- H-Bond Donors
- Total Ring Count
- Aromatic Ring Count
- Aliphatic Ring Count
- TPSA
- Molar Refractivity
- Formal Charge
- Valence electron count if useful

Use authoritative RDKit functions.

Example:

```
Molecular Weight       180.16 g/mol
TPSA                    63.60 Å²
H-Bond Acceptors         4
H-Bond Donors            1
Rotatable Bonds          2
Fraction Csp3            0.11

```

---

# 13. DESCRIPTOR ENGINE

Create a generic descriptor engine so advanced users can access additional RDKit descriptors.

Possible categories:

### Constitutional

### Topological

### Electronic

### Surface

### Lipinski

### Fragment descriptors

Where practical provide a separate:

```
Advanced Descriptors

```

tab containing the full list of supported RDKit descriptors.

Allow:

```
Download All Descriptors CSV

```

Do not overload the main dashboard with hundreds of descriptors.

---

# 14. LIPOPHILICITY

Create a Lipophilicity section.

At minimum calculate:

## Wildman-Crippen / RDKit MolLogP

Label clearly:

```
Crippen LogP

```

Also display:

```
Molar Refractivity

```

If additional published lipophilicity models are implemented, each must have:

- Model name
- Scientific reference
- Implementation method
- Applicability warning

Do not invent values for:

- iLOGP
- XLOGP3
- MLOGP
- SILICOS-IT

unless those algorithms/models have genuinely been implemented.

If you create a consensus value, call it:

```
Application Consensus LogP

```

and document exactly how it was calculated.

---

# 15. WATER SOLUBILITY

Implement the published ESOL model.

Calculate:

```
ESOL predicted LogS
Predicted molar solubility
Predicted mg/mL solubility
Qualitative solubility category

```

Clearly identify:

```
Model: ESOL

```

Use the published equation correctly rather than an arbitrary approximation.

Calculate:

```
Solubility mol/L = 10^LogS

```

Then:

```
mg/mL = mol/L × molecular weight

```

with correct unit handling.

Include a qualitative classification and clearly document the thresholds used.

If additional solubility models are added later, place them separately.

Never label approximations as SILICOS-IT or Ali models unless those exact published models have been properly implemented.

---

# 16. PHARMACOKINETICS / ADME

Create a Pharmacokinetics page.

Target outputs:

- GI absorption
- BBB permeation
- P-gp substrate probability/class
- CYP1A2 inhibition
- CYP2C19 inhibition
- CYP2C9 inhibition
- CYP2D6 inhibition
- CYP3A4 inhibition
- Skin permeability LogKp

Use scientifically defensible approaches.

Separate:

## Rule/model-derived estimates

from:

## Machine-learning predictions

Every ML prediction should ideally display:

```
Prediction
Probability/confidence
Model version
Applicability-domain indication

```

Example:

```
CYP3A4 Inhibition

Prediction: Likely inhibitor
Probability: 0.78
Model version: CYP3A4_RF_v1
Applicability: Inside model domain

```

Do not pretend confidence is experimentally validated certainty.

---

# 17. GI ABSORPTION AND BBB

Implement a BOILED-Egg-inspired physicochemical classifier based on the published relationship between:

- WLOGP/lipophilicity
- TPSA

If exact SwissADME WLOGP is unavailable, clearly state which LogP estimator the application uses.

Do not falsely claim the prediction is identical to SwissADME.

Output:

```
Predicted GI absorption:
High / Low

Predicted BBB permeation:
Yes / No

```

Add explanation.

---

# 18. P-GLYCOPROTEIN MODEL

Create a modular P-gp substrate model interface.

The code must support future trained models stored under:

```
models/

```

Example:

```
pgp_model.pkl
pgp_scaler.pkl
pgp_features.json
pgp_metadata.json

```

If there is no validated model available initially:

- Do not generate fake predictions.
- Mark the feature as "Model unavailable."
- Allow the rest of the analysis to work.

Architecture must make adding a validated model easy.

---

# 19. CYP450 MODELS

Provide architecture for these five major CYP enzymes:

```
CYP1A2
CYP2C19
CYP2C9
CYP2D6
CYP3A4

```

Each model should have independent files.

Example:

```
models/
    cyp1a2/
    cyp2c19/
    cyp2c9/
    cyp2d6/
    cyp3a4/

```

Each should contain:

```
model.pkl
features.json
metadata.json

```

Metadata should include:

```
model_name
version
algorithm
training_dataset
sample_count
feature_list
performance
validation method
publication/reference
applicability domain
date

```

Never ship dummy ML models and present their outputs as scientific predictions.

---

# 20. SKIN PERMEABILITY

Implement a published skin permeability LogKp equation if scientifically appropriate.

Display:

```
Skin Permeability
Log Kp = ...
Unit: log(cm/s)

```

Add interpretation such as:

```
More-negative values generally indicate lower predicted skin permeation.

```

State the equation and source in the Methods section.

---

# 21. DRUG-LIKENESS

Create a comprehensive Drug-Likeness module.

Implement:

## Lipinski Rule of Five

Evaluate appropriate criteria such as:

- Molecular weight
- LogP
- H-bond donors
- H-bond acceptors

Show:

```
Lipinski
PASS

Violations: 0

```

Display each criterion individually.

---

# 22. GHOSE FILTER

Implement the published Ghose filter exactly.

Show:

```
Ghose Filter
PASS / FAIL

Violations:
...

```

Document threshold ranges.

---

# 23. VEBER RULE

Implement:

- Rotatable bonds
- TPSA

Show criteria and violations.

---

# 24. EGAN RULE

Implement the published Egan rule with the correct descriptors and thresholds.

Document the method.

---

# 25. MUEGGE RULE

Implement the published Muegge filter.

Display every violation rather than only PASS/FAIL.

---

# 26. DRUG-LIKENESS COMPARISON TABLE

Create a table:

| RuleResultViolations |      |   |
| -------------------- | ---- | - |
| Lipinski             | Pass | 0 |
| Ghose                | Pass | 0 |
| Veber                | Pass | 0 |
| Egan                 | Pass | 0 |
| Muegge               | Pass | 0 |

Use visual indicators:

```
✓ Pass
⚠ Warning
✕ Fail

```

Do not rely on color alone; text labels are required for accessibility.

---

# 27. BIOAVAILABILITY SCORE

If implementing the Abbott bioavailability score or another published rule-based score, use the actual published methodology.

Show:

```
Bioavailability Score
0.55

```

Provide a tooltip explaining what this value represents.

Never imply that it is the predicted absolute human oral bioavailability percentage.

---

# 28. MEDICINAL CHEMISTRY

Create a dedicated Medicinal Chemistry section.

Include:

- PAINS
- Brenk alerts
- Lead-likeness
- Synthetic Accessibility
- Structural alerts
- Optional unwanted substructure filters

---

# 29. PAINS FILTERS

Use RDKit FilterCatalog where appropriate.

Display:

```
PAINS Alerts
0

```

or:

```
PAINS Alerts
2

Detected patterns:
...

```

Explain:

```
PAINS alerts identify substructures associated with assay-interference risk. An alert does not automatically prove that a compound is inactive or unsuitable.

```

---

# 30. BRENK FILTER

Use RDKit's appropriate filter catalog.

Display:

```
Brenk Alerts

```

and list each identified pattern.

Provide interpretation.

---

# 31. LEAD-LIKENESS

Implement a published lead-likeness rule.

Show:

```
Lead-like:
Yes / No

Violations:
...

```

Document exact thresholds.

---

# 32. SYNTHETIC ACCESSIBILITY

Use the established RDKit implementation of the Ertl-Schuffenhauer synthetic accessibility score where legally and technically appropriate.

Display:

```
Synthetic Accessibility
2.4 / 10

```

Add interpretation:

```
Lower values generally correspond to molecules predicted to be easier to synthesize, while higher values correspond to increasing synthetic complexity.

```

Avoid absolute statements.

---

# 33. BIOAVAILABILITY RADAR

Create an interactive radar chart with Plotly.

Six dimensions:

```
LIPO
SIZE
POLAR
INSOLU
INSATU
FLEX

```

Represent:

- Molecule profile
- Desirable physicochemical zone

The plot should be visually similar in concept to a bioavailability radar but not copy SwissADME artwork or branding.

Include explanations:

```
LIPO   = Lipophilicity
SIZE   = Molecular size
POLAR  = Polarity
INSOLU = Insolubility
INSATU = Saturation
FLEX   = Flexibility

```

Display the raw underlying values beneath the plot.

---

# 34. BOILED-EGG VISUALIZATION

Create a professional Plotly scatter visualization.

Axes:

```
X = chosen LogP descriptor
Y = TPSA

```

Show approximate physicochemical regions representing:

- GI absorption region
- BBB-permeation region

Plot the user's molecule.

For multiple compounds, display all compounds.

If P-gp predictions are available, encode them visually.

Include a legend.

Use wording such as:

```
BOILED-Egg-inspired analysis

```

unless the exact published method is implemented.

Provide the methodological explanation in the app.

---

# 35. TOP SUMMARY DASHBOARD

After analysis, show a compact summary before detailed tabs.

Example:

```
────────────────────────────────────
MOLECULAR SUMMARY
────────────────────────────────────

MW                      180.16
LogP                      1.31
TPSA                     63.60
ESOL LogS                -1.15

Lipinski                 ✓ Pass
Ghose                    ✓ Pass
Veber                    ✓ Pass
Egan                     ✓ Pass
Muegge                   ✓ Pass

GI Absorption            High
BBB Permeation           No

PAINS                     0
Brenk Alerts              0
Synthetic Accessibility   2.4
────────────────────────────────────

```

Cards should be clean and responsive.

---

# 36. AUTOMATIC SCIENTIFIC INTERPRETATION

Create an interpretation engine.

For each major property return:

```
{
    "property": "...",
    "value": ...,
    "unit": "...",
    "reference_range": "...",
    "status": "...",
    "interpretation": "...",
    "method": "..."
}

```

Use restrained scientific language.

Avoid:

```
This compound will be orally bioavailable.

```

Prefer:

```
The physicochemical profile is consistent with several commonly used oral drug-likeness criteria; experimental assessment is still required.

```

---

# 37. OVERALL RESEARCH SUMMARY

Generate an automatic paragraph such as:

```
The analyzed molecule has a molecular weight of ..., a calculated LogP of ..., and a TPSA of .... It satisfies ... of the five implemented drug-likeness filters. The ESOL model predicts ... aqueous solubility. No PAINS alerts were detected, while ... Brenk alert(s) were identified. These computational results provide preliminary guidance for compound prioritization but do not replace experimental pharmacokinetic, toxicity, efficacy or synthetic validation.

```

Make this downloadable in the report.

---

# 38. OPTIONAL APPLICATION SCORE

Create an optional proprietary application score:

```
Drug Candidate Profile Score
82 / 100

```

But clearly label:

```
ChemiScope Research Prioritization Score

```

Never label it as:

```
SwissADME score
Clinical efficacy score
Drug approval score

```

Possible components:

```
Physicochemical profile
Drug-likeness
Solubility
Absorption-related characteristics
Medicinal chemistry alerts
Synthetic accessibility

```

Document the exact scoring formula.

Allow users to turn this experimental score off.

---

# 39. BATCH ANALYSIS

Allow analysis of many molecules.

Input:

- CSV
- Excel
- SDF
- multiline SMILES

Generate a DataFrame containing:

```
Compound
SMILES
Formula
MW
Exact MW
LogP
TPSA
HBA
HBD
Rotatable Bonds
Fraction Csp3
ESOL LogS
GI Absorption
BBB
Lipinski
Ghose
Veber
Egan
Muegge
PAINS
Brenk
SA Score

```

Allow:

- Sorting
- Filtering
- Search
- Download CSV
- Download Excel

For invalid entries:

```
Status = Invalid SMILES

```

Continue processing all other molecules.

---

# 40. MOLECULE COMPARISON

Create a dedicated Compare Molecules page.

Allow 2–10 compounds to be compared.

Display:

### Comparison table

### Radar chart

### Bar plots for:

- MW
- LogP
- TPSA
- LogS
- HBD
- HBA
- Rotatable bonds
- SA score

### Drug-likeness comparison

### BOILED-Egg comparison

### 2D structure cards

Allow user selection from batch results.

---

# 41. SEARCH AND SORT

For batch tables implement:

- Search by compound
- Filter by molecular weight
- Filter by LogP
- Filter by TPSA
- Filter by LogS
- Lipinski pass filter
- PAINS filter
- SA score filtering
- Ranking

---

# 42. DOWNLOADS AND EXPORTS

Provide download options for:

## Molecular data

```
CSV
Excel
JSON

```

## Structures

```
PNG
SVG
SDF
MOL
PDB

```

## Figures

```
2D structure PNG
Bioavailability Radar PNG
BOILED-Egg PNG

```

## Reports

```
PDF
HTML

```

A DOCX report can be added if practical.

---

# 43. SCIENTIFIC PDF REPORT

Generate a professional report with:

1. Application title
2. Date/time
3. Molecule name
4. Input SMILES
5. Canonical SMILES
6. 2D structure
7. Molecular identity
8. Physicochemical properties
9. Lipophilicity
10. Solubility
11. Pharmacokinetic predictions
12. Drug-likeness
13. Medicinal chemistry
14. Bioavailability Radar
15. BOILED-Egg
16. Scientific interpretation
17. Methods
18. References
19. Disclaimer

Make the PDF suitable for attachment to an undergraduate research record.

---

# 44. METHODS PAGE

Create a Methods & References page.

For every calculation explain:

```
Property
Algorithm/model
Software implementation
Reference
Limitations

```

For example:

```
Molecular descriptors:
RDKit

LogP:
Wildman-Crippen method through RDKit

Solubility:
ESOL

Synthetic accessibility:
Ertl-Schuffenhauer implementation

2D structure:
RDKit

3D conformer:
RDKit ETKDG
MMFF94/UFF geometry optimization

```

If ML models are added, show their validation performance.

---

# 45. SCIENTIFIC DISCLAIMER

Display clearly:

```
This application provides computational estimates intended for research and educational purposes. Predictions should not be interpreted as experimentally confirmed pharmacokinetic, toxicological, therapeutic or clinical properties. Results should be validated using appropriate experimental and/or clinical methods before decision-making.

```

---

# 46. MODEL TRANSPARENCY

Every predictive model must expose:

- Model name
- Model version
- Prediction type
- Features used
- Training dataset source
- Performance metrics
- Applicability domain
- Reference

Create:

```
model_metadata.json

```

Do not hide model limitations.

---

# 47. MISSING MODEL HANDLING

The application must never fabricate predictions.

If a validated model has not yet been implemented:

```
P-gp Substrate
Model not installed

```

or:

```
CYP2D6 Inhibition
Prediction unavailable

```

The rest of the software should still function.

---

# 48. SOFTWARE ARCHITECTURE

Do not put everything in one `app.py`.

Use a modular architecture similar to:

```
chemiscope-adme/
│
├── app.py
├── requirements.txt
├── README.md
├── LICENSE
├── .gitignore
├── config.py
│
├── .streamlit/
│   └── config.toml
│
├── pages/
│   ├── 1_🔬_Molecular_Analysis.py
│   ├── 2_📊_Batch_Analysis.py
│   ├── 3_⚖️_Compare_Molecules.py
│   ├── 4_📄_Reports.py
│   ├── 5_📚_Methods.py
│   └── 6_ℹ️_About.py
│
├── core/
│   ├── __init__.py
│   ├── molecule.py
│   ├── standardization.py
│   ├── descriptors.py
│   ├── physicochemical.py
│   ├── lipophilicity.py
│   ├── solubility.py
│   ├── pharmacokinetics.py
│   ├── druglikeness.py
│   ├── medicinal_chemistry.py
│   ├── interpretation.py
│   ├── batch.py
│   └── validation.py
│
├── structures/
│   ├── structure_2d.py
│   └── structure_3d.py
│
├── models/
│   ├── README.md
│   ├── pgp/
│   ├── cyp1a2/
│   ├── cyp2c19/
│   ├── cyp2c9/
│   ├── cyp2d6/
│   └── cyp3a4/
│
├── visualization/
│   ├── radar.py
│   ├── boiled_egg.py
│   ├── comparison.py
│   └── charts.py
│
├── reports/
│   ├── pdf_report.py
│   ├── html_report.py
│   └── export.py
│
├── utils/
│   ├── constants.py
│   ├── formatting.py
│   ├── files.py
│   └── caching.py
│
├── data/
│   ├── references.json
│   ├── thresholds.json
│   └── example_molecules.csv
│
├── assets/
│   ├── logo.png
│   └── styles.css
│
└── tests/
    ├── test_smiles.py
    ├── test_descriptors.py
    ├── test_solubility.py
    ├── test_druglikeness.py
    ├── test_filters.py
    ├── test_3d.py
    └── test_batch.py

```

---

# 49. REQUIREMENTS.TXT

Create a deployment-compatible `requirements.txt`.

Consider dependencies such as:

```
streamlit
rdkit
pandas
numpy
scipy
scikit-learn
joblib
plotly
matplotlib
Pillow
requests
openpyxl
py3Dmol
stmol
reportlab
pubchempy

```

Only include packages actually used.

Pin versions when necessary for reproducibility.

Ensure compatibility with Streamlit Community Cloud.

---

# 50. STREAMLIT SESSION STATE

Use `st.session_state` properly.

Store:

```
Current molecule
Current RDKit Mol
Current analysis result
Batch dataset
Selected comparison molecules
Generated figures

```

Changing between pages must not unnecessarily delete results.

---

# 51. STREAMLIT CACHING

Use:

```
@st.cache_data

```

for repeatable data computations where suitable.

Use:

```
@st.cache_resource

```

for:

- ML models
- large static resources

Do not cache invalid objects incorrectly.

---

# 52. USER INTERFACE DESIGN

Use a modern scientific visual identity.

Requirements:

- Professional
- Minimal
- Clean
- Responsive
- High contrast
- Clear section headings
- Appropriate icons
- Cards
- Tabs
- Expanders
- Tooltips
- Progress indicators

Recommended layout:

```
──────────────────────────────────────
Compound Name           Analyze
SMILES Input
──────────────────────────────────────

[2D STRUCTURE]     [3D STRUCTURE]

MW       LogP      TPSA       LogS
180.16   1.31      63.60      -1.15

Lipinski ✓
GI High
BBB No
PAINS 0

──────────────────────────────────────

Tabs:

Overview
Identity
Physicochemical
Lipophilicity
Solubility
ADME
Drug-Likeness
Medicinal Chemistry
Visualizations
Report

```

---

# 53. RESPONSIVE DESIGN

The app should work well on:

- Desktop
- Laptop
- Tablet

Avoid fixed-width layouts that break smaller screens.

---

# 54. ACCESSIBILITY

Do not communicate PASS/FAIL with colors alone.

Use:

```
✓ PASS
⚠ WARNING
✕ FAIL

```

Add useful tooltips.

Maintain sufficient contrast.

---

# 55. ERROR HANDLING

Implement robust error handling around:

- Invalid SMILES
- RDKit parsing
- 3D conformer generation
- MMFF optimization
- File upload
- Invalid CSV
- Missing columns
- ML model loading
- PubChem connection
- Report generation
- Image generation

Never expose long Python tracebacks to normal users.

Offer clear troubleshooting information.

---

# 56. LOGGING

Add Python logging.

Log:

- App startup
- Analysis requests
- Parsing errors
- Model loading
- Batch failures
- Export errors

Do not log confidential molecular datasets unless explicitly intended.

---

# 57. TESTING

Create automated tests with pytest.

At minimum test:

### SMILES parsing

Valid:

```
CCO
CC(=O)OC1=CC=CC=C1C(=O)O

```

Invalid:

```
THIS_IS_NOT_SMILES

```

### Descriptor correctness

Validate known molecules.

### Drug-likeness rules

### PAINS/Brenk implementation

### ESOL calculation

### 3D structure generation

### Batch processing

### Missing-model behavior

---

# 58. REFERENCE COMPOUNDS FOR TESTING

Use common compounds such as:

- Ethanol
- Aspirin
- Ibuprofen
- Caffeine
- Paracetamol
- Diclofenac
- Metformin

Compare basic RDKit-derived descriptors with trusted reference values where appropriate.

Tolerance should be defined for floating-point properties.

---

# 59. DATA VALIDATION

For batch input validate:

- Name
- SMILES
- Duplicate structures
- Missing SMILES
- NaN values

Generate a data-quality summary:

```
Total compounds       100
Valid molecules        96
Invalid molecules       3
Missing SMILES          1
Duplicates               4

```

---

# 60. DUPLICATE DETECTION

Use canonical SMILES and/or InChIKey to identify duplicates.

Allow the user to:

```
Keep duplicates
Remove duplicates
Review duplicates

```

---

# 61. PERFORMANCE

The app should analyze a single molecule quickly.

Batch processing should show:

```
Processing 42 / 100 compounds

```

Use `st.progress`.

Avoid recomputing identical descriptors repeatedly.

---

# 62. GITHUB README

Generate a professional README containing:

```
# ChemiScope ADME

Overview
Features
Screenshots
Installation
Usage
Project Structure
Scientific Methods
Deployment
Testing
Limitations
Disclaimer
References
License
Contributing

```

---

# 63. LOCAL INSTALLATION

README instructions should include:

```
git clone <repository-url>
cd chemiscope-adme

python -m venv .venv

```

Windows:

```
.venv\Scripts\activate

```

macOS/Linux:

```
source .venv/bin/activate

```

Then:

```
pip install -r requirements.txt
streamlit run app.py

```

---

# 64. WINDOWS TROUBLESHOOTING

Since this project is likely to be developed on Windows, include troubleshooting for:

```
streamlit is not recognized

```

Correct commands:

```
python -m streamlit run app.py

```

or after environment activation:

```
streamlit run app.py

```

Do not incorrectly tell users to run:

```
.streamlit run app.py

```

because `.streamlit` is the configuration directory, not the Streamlit executable.

---

# 65. STREAMLIT CLOUD DEPLOYMENT

Prepare the GitHub repository so it can be deployed directly.

Deployment flow:

```
GitHub repository
        ↓
Streamlit Community Cloud
        ↓
Select repository
        ↓
Select branch
        ↓
Select app.py
        ↓
Deploy

```

Ensure:

- requirements.txt exists
- imports are compatible
- relative file paths are correct
- resources load from repository paths
- local Windows-only paths are never hardcoded

---

# 66. CONFIGURATION SYSTEM

Create a central configuration file.

Example:

```
APP_NAME = "ChemiScope ADME"
APP_VERSION = "1.0.0"
APP_SUBTITLE = "Integrated Molecular & ADME Analysis"

```

Thresholds and model paths should not be scattered through UI files.

---

# 67. VERSIONING

Show in footer:

```
ChemiScope ADME v1.0.0

```

Use semantic versioning:

```
1.0.0
1.1.0
1.2.0
2.0.0

```

---

# 68. METHODS AND CITATIONS

Every published equation/filter/model should have a citation.

Maintain:

```
data/references.json

```

Example structure:

```
{
  "esol": {
    "name": "ESOL",
    "authors": "...",
    "year": "...",
    "doi": "..."
  }
}

```

Display citations on the Methods page and include them in reports.

---

# 69. SCIENTIFIC INTEGRITY RULES

These rules are mandatory.

1. Never fabricate molecular properties.
2. Never invent an ML model.
3. Never call an RDKit LogP value "SwissADME iLOGP."
4. Never call approximate calculations exact SwissADME predictions.
5. Never claim predicted values are experimental values.
6. Clearly separate calculated descriptors from predicted properties.
7. Clearly identify equations.
8. Clearly identify model versions.
9. Document limitations.
10. Keep calculations reproducible.
11. Do not scrape proprietary/restricted web services.
12. Use published/open methods whenever possible.
13. Ensure units are correct.
14. Include applicability-domain warnings for machine-learning predictions.
15. Never claim that computational analysis establishes clinical safety or efficacy.

---

# 70. CALCULATED VS PREDICTED LABELING

Use explicit labels.

## Calculated

Examples:

```
Molecular Weight
TPSA
HBA
HBD
Rotatable bonds
Formula

```

## Estimated

Examples:

```
ESOL LogS
Skin LogKp

```

## Predicted

Examples:

```
P-gp substrate
CYP inhibition

```

This distinction should be visible to users.

---

# 71. MODEL CONFIDENCE

Where ML probability is available display:

```
Predicted Class
Probability
Confidence Category

```

Example:

```
CYP3A4 inhibitor
Probability: 0.81
Confidence: High

```

Confidence thresholds must be documented.

---

# 72. APPLICABILITY DOMAIN

Design an applicability-domain module for future QSAR models.

Possible methods:

- Descriptor range checking
- Distance in feature space
- Nearest-neighbor similarity
- Leverage where appropriate

Output:

```
Applicability Domain:
Inside / Borderline / Outside

```

---

# 73. MOLECULAR SIMILARITY – FUTURE-READY MODULE

Design the architecture so a future version can include:

```
Morgan fingerprint
MACCS keys
Tanimoto similarity
Similarity matrix

```

For comparison mode, optionally implement Morgan fingerprints now.

Allow:

```
Compare similarity between selected molecules

```

Generate a matrix/heatmap.

---

# 74. SUBSTRUCTURE SEARCH – FUTURE READY

Prepare architecture for:

```
SMARTS substructure search

```

Users could enter a SMARTS query and identify matching molecules from a batch dataset.

This can be added after the core application is stable.

---

# 75. FUTURE ADMET EXPANSION

Design modules so future versions can support:

### Toxicity

- AMES
- hERG
- Hepatotoxicity
- Carcinogenicity
- Acute toxicity

### Additional ADME

- Plasma protein binding
- Clearance
- Half-life
- Caco-2
- Bioavailability
- Volume of distribution

Do not implement fake versions merely to fill the dashboard.

---

# 76. FUTURE DRUG-DISCOVERY MODULES

Architecture should support future addition of:

```
Molecular docking
Target prediction
QSAR
Similarity search
Virtual screening
Pharmacophore analysis
Molecular fingerprints
Protein-ligand interaction analysis

```

Do not mix these into version 1 unless core functionality is stable.

---

# 77. CODE QUALITY

Code must be:

- Modular
- Readable
- Typed where useful
- Documented
- PEP 8 compliant
- Reusable
- Testable

Use docstrings such as:

```
def calculate_physicochemical_properties(mol):
    """
    Calculate core physicochemical descriptors for an RDKit molecule.

    Parameters
    ----------
    mol : rdkit.Chem.Mol

    Returns
    -------
    dict
        Calculated molecular properties.
    """

```

---

# 78. RESULT DATA MODEL

Create a standard result object.

Example:

```
{
    "identity": {},
    "physicochemical": {},
    "lipophilicity": {},
    "solubility": {},
    "pharmacokinetics": {},
    "druglikeness": {},
    "medicinal_chemistry": {},
    "visualization_data": {},
    "interpretation": {},
    "metadata": {}
}

```

All pages should consume this standardized result instead of independently recalculating properties.

---

# 79. ANALYSIS PIPELINE

Create a centralized analysis function such as:

```
def analyze_molecule(smiles: str, name: str | None = None):
    ...

```

Suggested flow:

```
SMILES
  ↓
Validation
  ↓
RDKit molecule
  ↓
Identity
  ↓
Descriptors
  ↓
Physicochemical properties
  ↓
Lipophilicity
  ↓
Solubility
  ↓
Drug-likeness
  ↓
Medicinal chemistry
  ↓
ADME models
  ↓
Interpretation
  ↓
Visualizations
  ↓
Report-ready object

```

---

# 80. FRONT-END DETAILS

Use Streamlit features appropriately:

```
st.set_page_config()
st.sidebar
st.tabs()
st.columns()
st.metric()
st.dataframe()
st.plotly_chart()
st.download_button()
st.expander()
st.popover()
st.progress()
st.status()

```

Do not overuse custom HTML where standard Streamlit components work.

---

# 81. PROPERTY HELP SYSTEM

Every technical property should include a tooltip or info icon.

Example:

```
TPSA ⓘ

```

Description:

```
Topological polar surface area estimates molecular polarity from polar atom fragments and is commonly used in medicinal chemistry when considering permeability-related properties.

```

---

# 82. RAW DATA VIEW

Advanced users should have:

```
Show Raw Analysis JSON

```

inside an expander.

Provide JSON download.

---

# 83. REPORT REPRODUCIBILITY

Every report should include:

```
Application version
RDKit version
Python version
Analysis date
Model versions

```

This is essential for scientific reproducibility.

---

# 84. PRIVACY

Default behavior:

- Do not upload compounds to external services.
- Process molecules locally in the application whenever possible.

If PubChem lookup is enabled, inform the user that an external request may occur.

---

# 85. SECURITY

For uploaded files:

- Validate file extensions.
- Limit file size.
- Never execute uploaded content.
- Sanitize filenames.
- Avoid arbitrary file system paths.

---

# 86. ACCEPTANCE CRITERIA

Version 1 should not be considered complete until:

### Input

✓ Valid SMILES accepted
✓ Invalid SMILES handled safely
✓ CSV batch input works

### Structures

✓ 2D structure generated
✓ 3D conformer generated
✓ Interactive rotation/zoom works
✓ Structure downloads work

### Molecular properties

✓ Identity calculated
✓ Physicochemical descriptors calculated
✓ Crippen LogP calculated
✓ ESOL implemented correctly

### Drug-likeness

✓ Lipinski
✓ Ghose
✓ Veber
✓ Egan
✓ Muegge

### Medicinal chemistry

✓ PAINS
✓ Brenk
✓ Lead-likeness
✓ SA score

### Visualization

✓ Bioavailability Radar
✓ BOILED-Egg-style plot

### Workflow

✓ Single analysis
✓ Batch analysis
✓ Comparison mode
✓ CSV/Excel export
✓ PDF report

### Quality

✓ Tests pass
✓ README complete
✓ GitHub-ready
✓ Streamlit Cloud-ready

---

# 87. DEVELOPMENT PHASES

Build the application systematically.

## Phase 1 – Foundation

Create:

- Repository
- Environment
- app.py
- configuration
- navigation
- README
- requirements

## Phase 2 – Molecular engine

Implement:

- SMILES parsing
- identity
- descriptors
- 2D structure

## Phase 3 – 3D engine

Implement:

- ETKDG
- MMFF/UFF optimization
- interactive py3Dmol viewer
- downloads

## Phase 4 – Physicochemical analysis

Implement:

- descriptors
- Crippen LogP
- ESOL
- interpretation

## Phase 5 – Drug-likeness

Implement:

- Lipinski
- Ghose
- Veber
- Egan
- Muegge

## Phase 6 – Medicinal chemistry

Implement:

- PAINS
- Brenk
- Lead-likeness
- SA score

## Phase 7 – Visualizations

Implement:

- Bioavailability Radar
- BOILED-Egg

## Phase 8 – Batch and comparison

Implement:

- CSV/Excel
- ranking
- filtering
- molecule comparison

## Phase 9 – Reporting

Implement:

- CSV
- Excel
- JSON
- PDF

## Phase 10 – ADME ML models

Only integrate scientifically validated models.

## Phase 11 – Testing and deployment

Complete:

- pytest
- error handling
- GitHub setup
- Streamlit Community Cloud deployment

---

# 88. DEVELOPMENT RESPONSE FORMAT

Do not give me only general explanations.

I want actual implementation.

When developing the project, provide output in this sequence:

### STEP 1

Show final folder structure.

### STEP 2

Generate `requirements.txt`.

### STEP 3

Generate `config.py`.

### STEP 4

Generate core molecular parser.

### STEP 5

Generate descriptor engine.

### STEP 6

Generate physicochemical calculations.

### STEP 7

Generate 2D structure module.

### STEP 8

Generate 3D structure module.

### STEP 9

Generate lipophilicity module.

### STEP 10

Generate ESOL module.

### STEP 11

Generate drug-likeness module.

### STEP 12

Generate medicinal-chemistry module.

### STEP 13

Generate interpretation engine.

### STEP 14

Generate Bioavailability Radar.

### STEP 15

Generate BOILED-Egg visualization.

### STEP 16

Generate Single Molecule Streamlit page.

### STEP 17

Generate Batch Analysis page.

### STEP 18

Generate Comparison page.

### STEP 19

Generate report generator.

### STEP 20

Generate Methods/About pages.

### STEP 21

Generate tests.

### STEP 22

Generate README.

### STEP 23

Explain GitHub upload.

### STEP 24

Explain Streamlit Cloud deployment.

Do not leave code sections as:

```
# TODO

```

unless the feature genuinely requires an external validated model that has not yet been supplied.

---

# 89. COMPLETE FILE RULE

Whenever you modify an existing Python file, return the **complete updated file** unless I specifically request only a patch.

At the top state:

```
File: core/descriptors.py

```

Then provide the complete code.

This prevents partial-code integration errors.

---

# 90. DEPENDENCY RULE

Before using a new package:

1. Confirm why it is needed.
2. Add it to requirements.txt.
3. Confirm it works with the chosen Python version.
4. Avoid unnecessary dependencies.

---

# 91. INITIAL VERSION PRIORITY

For version 1.0, prioritize scientifically solid calculations over having the maximum number of predictions.

A reliable application containing:

- Molecular identity
- 2D
- 3D
- physicochemical descriptors
- LogP
- ESOL
- drug-likeness
- medicinal chemistry
- radar
- BOILED-Egg
- batch analysis
- comparison
- reports

is preferable to including unvalidated CYP/P-gp predictions.

---

# 92. FINAL PRODUCT GOAL

The completed software should allow this workflow:

```
User opens web application
        ↓
Enters SMILES
        ↓
Clicks ANALYZE MOLECULE
        ↓
SMILES is validated
        ↓
2D molecular structure appears
        ↓
Interactive 3D structure appears
        ↓
Molecular identity is calculated
        ↓
Physicochemical properties appear
        ↓
Lipophilicity is calculated
        ↓
Solubility is estimated
        ↓
ADME predictions appear where validated
        ↓
Drug-likeness rules are evaluated
        ↓
PAINS/Brenk alerts are checked
        ↓
Synthetic accessibility is calculated
        ↓
Bioavailability Radar is generated
        ↓
BOILED-Egg analysis is generated
        ↓
Automatic scientific interpretation appears
        ↓
User downloads complete report

```

The result should feel like a genuine **research-grade cheminformatics platform**, not a simple Streamlit calculator.

---

# 93. EXAMPLE EXPECTED OUTPUT

For an entered SMILES, the interface should ultimately resemble:

```
================================================
CHEMISCOPE ADME
Molecular Analysis
================================================

Compound
Aspirin

Input SMILES
CC(=O)OC1=CC=CC=C1C(=O)O

Canonical SMILES
CC(=O)Oc1ccccc1C(=O)O

Molecular Formula
C9H8O4

[2D STRUCTURE]             [INTERACTIVE 3D VIEWER]

------------------------------------------------

MOLECULAR PROFILE

MW             180.16 g/mol
Exact MW       ...
LogP           ...
TPSA           ...
HBA            ...
HBD            ...
Rotatable      ...
Fraction Csp3  ...

------------------------------------------------

SOLUBILITY

ESOL LogS      ...
Solubility     ... mg/mL
Class          ...

------------------------------------------------

DRUG-LIKENESS

Lipinski       ✓ PASS
Ghose          ✓ PASS
Veber          ✓ PASS
Egan           ✓ PASS
Muegge         ✓ PASS

------------------------------------------------

MEDICINAL CHEMISTRY

PAINS           0
Brenk           0
Lead-like       YES
SA Score        ...

------------------------------------------------

ADME

GI Absorption        ...
BBB                  ...
P-gp                 Model availability dependent
CYP1A2               Model availability dependent
CYP2C19              Model availability dependent
CYP2C9               Model availability dependent
CYP2D6               Model availability dependent
CYP3A4               Model availability dependent
Skin LogKp           ...

------------------------------------------------

BIOAVAILABILITY RADAR

[INTERACTIVE PLOT]

------------------------------------------------

BOILED-EGG

[INTERACTIVE PLOT]

------------------------------------------------

SCIENTIFIC INTERPRETATION

...

------------------------------------------------

DOWNLOAD

[CSV]
[EXCEL]
[JSON]
[PDF REPORT]
[SDF]
[PDB]
[2D PNG]

```

---

# 94. FINAL INSTRUCTION TO THE DEVELOPMENT AI

Start by creating **Version 1.0** of this application.

Do not attempt to generate the entire application in a single massive unstructured Python file.

Develop it module by module.

Prioritize:

1. Scientific correctness
2. Reproducibility
3. User-friendly interface
4. Clear interpretation
5. Robust error handling
6. Modular architecture
7. GitHub compatibility
8. Streamlit Cloud deployment
9. Expandability for future QSAR/ADMET functionality

Before implementing any scientific equation or filter, verify the original published methodology and implement the actual equation/criteria rather than inventing approximations.

When an exact predictive model is unavailable, state that clearly instead of fabricating an output.

The final software should be suitable for cheminformatics education, undergraduate research, medicinal-chemistry screening and preliminary computational drug-discovery analysis.

**Now begin with Phase 1: create the complete GitHub-ready project architecture, requirements.txt, application configuration and professional Streamlit home page. Then proceed sequentially through the remaining development phases.**