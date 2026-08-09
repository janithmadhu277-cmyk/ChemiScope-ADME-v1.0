from core.pharmacokinetics import adme_model_availability


def test_missing_models_are_not_fabricated():
    models = adme_model_availability()
    assert all(v["status"] == "Model unavailable" for v in models.values())
    assert all(v["prediction"] is None for v in models.values())
