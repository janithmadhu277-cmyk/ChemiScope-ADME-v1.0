# Optional validated ADME models

ChemiScope ADME v1.0 intentionally ships without P-gp or CYP classification models. Do not add dummy models.

For a future validated endpoint, create a directory containing `model.pkl`, `features.json`, and `metadata.json`.
Metadata should document model name/version, algorithm, training dataset, sample count, validation, performance, applicability domain, references and date.
