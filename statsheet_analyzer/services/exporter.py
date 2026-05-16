import pandas as pd
from fpdf import FPDF
import os
from datetime import datetime

class PDFReport(FPDF):
    def header(self):
        self.set_font('Arial', 'B', 15)
        self.cell(0, 10, 'StatSheet Analyzer Report', 0, 1, 'C')
        self.ln(10)

    def footer(self):
        self.set_y(-15)
        self.set_font('Arial', 'I', 8)
        self.cell(0, 10, f'Page {self.page_no()}', 0, 0, 'C')

def export_to_pdf(stats_dict, output_path):
    """
    Exports the statistics to a PDF file.
    
    :param stats_dict: Dictionary containing column name and its statistics
    :param output_path: Where to save the PDF
    """
    try:
        pdf = PDFReport()
        pdf.add_page()
        
        pdf.set_font("Arial", size=12)
        
        # Add generated timestamp
        pdf.cell(0, 10, f"Generated on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}", 0, 1)
        pdf.ln(5)
        
        # Add Statistics
        pdf.set_font("Arial", 'B', 14)
        pdf.cell(0, 10, "Descriptive Statistics", 0, 1)
        pdf.set_font("Arial", size=12)
        
        for col, stats in stats_dict.items():
            pdf.set_font("Arial", 'B', 12)
            pdf.cell(0, 10, f"Column: {col}", 0, 1)
            pdf.set_font("Arial", size=11)
            
            for key, value in stats.items():
                # Format float values for readability
                val_str = f"{value:.4f}" if isinstance(value, float) else str(value)
                pdf.cell(0, 8, f"{key}: {val_str}", 0, 1)
            pdf.ln(5)
            
        pdf.output(output_path)
        return True, "PDF exported successfully."
    except Exception as e:
        return False, str(e)

def export_cleaned_csv(df, output_path):
    """Exports the cleaned DataFrame to CSV."""
    try:
        df.to_csv(output_path, index=False)
        return True, "CSV exported successfully."
    except Exception as e:
        return False, str(e)
