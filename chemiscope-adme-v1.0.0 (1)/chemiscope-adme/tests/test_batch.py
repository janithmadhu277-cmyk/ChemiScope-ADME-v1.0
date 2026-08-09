import pandas as pd
from core.batch import analyze_batch


def test_batch_continues_after_invalid_row():
    df = pd.DataFrame({"Compound": ["Ethanol", "Bad"], "SMILES": ["CCO", "THIS_IS_NOT_SMILES"]})
    out, q = analyze_batch(df, "SMILES", "Compound")
    assert len(out) == 2
    assert q["valid"] == 1
    assert q["invalid"] == 1
