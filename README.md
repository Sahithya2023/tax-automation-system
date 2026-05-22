# Tax Automation System

A Python + Streamlit based tax automation project for Indian taxation workflows.

## Features

- Upload Form 16 PDF
- Extract Salary automatically
- Extract TDS automatically
- Auto-fill tax fields
- Old Regime Tax Calculation
- New Regime Tax Calculation
- Refund / Remaining Tax Estimation
- ITR Recommendation

## Project Structure

tax-automation-system/

├── app.py  
├── tax_engine.py  
├── pdf_reader.py  
├── README.md  
├── requirements.txt  

## Technologies Used

- Python
- Streamlit
- PyMuPDF (fitz)

## Run Project

Install dependencies:

pip install -r requirements.txt

Run:

streamlit run app.py

## Future Improvements

- OCR for scanned Form16
- AI Tax Assistant
- Tax Deduction Suggestions
- Database Integration