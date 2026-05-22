import fitz
import re
def clean_number(value):
    value = value.replace(",", "")
    value = value.split(".")[0]
    return int(value)
def extract_form16_data(
    pdf_path
):
    text = ""
    doc = fitz.open(
        pdf_path
    )
    for page in doc:
        text += (
            page.get_text()
            +
            "\n"
        )
    salary = 0
    tds = 0
    salary_patterns = [
        r"Total Gross Salary\s+([\d,]+\.\d+)",
        r"Gross Salary.*?([\d,]+\.\d+)",
        r"Total Income\s+([\d,]+\.\d+)"
    ]
    tds_patterns = [
        r"Tax Payable.*?([\d,]+\.\d+)",
        r"Tax Deducted.*?([\d,]+\.\d+)",
        r"Gross Tax Liability.*?([\d,]+\.\d+)"
    ]
    for pattern in salary_patterns:
        match = re.search(pattern,text,re.I | re.S)
        if match:
            salary = clean_number(match.group(1))
            break
    for pattern in tds_patterns:
        matches = re.findall(pattern,text,re.I | re.S)
        if matches:
            tds = clean_number(matches[-1])
            break
    return (salary,tds)