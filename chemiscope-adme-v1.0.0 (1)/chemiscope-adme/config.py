from pathlib import Path

APP_NAME = "ChemiScope ADME"
APP_VERSION = "1.0.0"
APP_SUBTITLE = "Integrated Molecular, Physicochemical, ADME, Drug-Likeness and Medicinal Chemistry Analysis Platform"
APP_SHORT_SUBTITLE = "SwissADME-inspired research and education platform"

ROOT_DIR = Path(__file__).resolve().parent
DATA_DIR = ROOT_DIR / "data"
ASSETS_DIR = ROOT_DIR / "assets"
MODELS_DIR = ROOT_DIR / "models"

MAX_SINGLE_HEAVY_ATOMS = 200
MAX_BATCH_ROWS = 5000
MAX_UPLOAD_MB = 50

DISCLAIMER = (
    "This application provides computational estimates intended for research and educational purposes. "
    "Predictions should not be interpreted as experimentally confirmed pharmacokinetic, toxicological, "
    "therapeutic or clinical properties. Results should be validated using appropriate experimental and/or "
    "clinical methods before decision-making."
)

EXAMPLES = {
    "Aspirin": "CC(=O)OC1=CC=CC=C1C(=O)O",
    "Ibuprofen": "CC(C)CC1=CC=C(C=C1)C(C)C(=O)O",
    "Caffeine": "CN1C=NC2=C1C(=O)N(C(=O)N2C)C",
    "Paracetamol": "CC(=O)NC1=CC=C(C=C1)O",
    "Ethanol": "CCO",
    "Diclofenac": "O=C(O)Cc1ccccc1Nc1c(Cl)cccc1Cl",
    "Metformin": "CN(C)C(=N)NC(=N)N",
}

MODEL_ENDPOINTS = ["P-gp", "CYP1A2", "CYP2C19", "CYP2C9", "CYP2D6", "CYP3A4"]
