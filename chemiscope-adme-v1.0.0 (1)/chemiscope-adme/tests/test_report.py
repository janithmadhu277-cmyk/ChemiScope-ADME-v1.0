from core.analysis import analyze_molecule
from reports.pdf_report import generate_pdf_report


def test_pdf_report():
    result = analyze_molecule("CCO", name="Ethanol")
    pdf = generate_pdf_report(result)
    assert pdf.startswith(b"%PDF")
    assert len(pdf) > 1000
