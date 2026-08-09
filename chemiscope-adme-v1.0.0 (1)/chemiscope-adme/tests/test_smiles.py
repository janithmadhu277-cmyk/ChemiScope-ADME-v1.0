from core.validation import validate_smiles


def test_valid_smiles():
    assert validate_smiles("CCO").valid
    assert validate_smiles("CC(=O)OC1=CC=CC=C1C(=O)O").valid


def test_invalid_smiles():
    result = validate_smiles("THIS_IS_NOT_SMILES")
    assert not result.valid
    assert result.error


def test_empty_smiles():
    assert not validate_smiles("").valid
