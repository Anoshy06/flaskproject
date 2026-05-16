import customtkinter as ctk
from tkinter import messagebox
from views.sidebar import Sidebar
from views.dashboard import Dashboard
from services.data_processor import DataProcessor
from services.exporter import export_to_pdf, export_cleaned_csv
import os

class App(ctk.CTk):
    def __init__(self):
        super().__init__()

        # Window config
        self.title("🎀 StatSheet Analyzer 🎀")
        self.geometry("1100x700")
        self.minsize(900, 600)
        self.configure(fg_color=("#FFF0F5", "#000000"))

        # set grid layout 1x2
        self.grid_rowconfigure(0, weight=1)
        self.grid_columnconfigure(1, weight=1)

        # Data Processor
        self.data_processor = DataProcessor()
        self.current_col = None

        # Sidebar
        self.sidebar = Sidebar(self, on_file_upload=self.handle_file_upload, on_theme_toggle=self.change_appearance_mode, width=250, corner_radius=0)
        self.sidebar.grid(row=0, column=0, sticky="nsew")

        # Dashboard
        self.dashboard = Dashboard(self, on_column_select=self.handle_column_select, on_export_pdf=self.handle_export_pdf, on_export_csv=self.handle_export_csv)
        self.dashboard.grid(row=0, column=1, sticky="nsew")

    def change_appearance_mode(self, new_appearance_mode: str):
        ctk.set_appearance_mode(new_appearance_mode)

    def handle_file_upload(self, file_path):
        success, msg = self.data_processor.load_file(file_path)
        if success:
            df_preview = self.data_processor.get_dataframe_preview()
            total_rows = len(self.data_processor.df)
            self.dashboard.update_data_table(df_preview, total_rows)
            self.dashboard.update_columns(self.data_processor.numeric_columns)
        else:
            messagebox.showerror("Upload Error", f"Failed to load file: {msg}")

    def handle_column_select(self, col_name):
        self.current_col = col_name
        stats = self.data_processor.get_column_stats(col_name)
        if stats:
            self.dashboard.update_stats(stats, col_name)
            self.dashboard.update_charts(self.data_processor.df[col_name], col_name)

    def handle_export_pdf(self):
        if self.data_processor.df is None or not self.data_processor.numeric_columns:
            messagebox.showwarning("Export Warning", "No data to export.")
            return
            
        # Collect stats for all numeric columns to include in PDF
        all_stats = {}
        for col in self.data_processor.numeric_columns:
            all_stats[col] = self.data_processor.get_column_stats(col)
            
        output_file = "stats_report.pdf"
        success, msg = export_to_pdf(all_stats, output_file)
            
        if success:
            messagebox.showinfo("Export Success", f"Report saved as {output_file}")
        else:
            messagebox.showerror("Export Error", msg)

    def handle_export_csv(self):
        if self.data_processor.df is None:
            messagebox.showwarning("Export Warning", "No data to export.")
            return
            
        output_file = "cleaned_data.csv"
        success, msg = export_cleaned_csv(self.data_processor.df, output_file)
        if success:
            messagebox.showinfo("Export Success", f"Cleaned data saved as {output_file}")
        else:
            messagebox.showerror("Export Error", msg)

if __name__ == "__main__":
    ctk.set_appearance_mode("Dark")
    app = App()
    app.mainloop()
