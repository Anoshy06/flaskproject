import customtkinter as ctk
from tkinter import filedialog
import os

class Sidebar(ctk.CTkFrame):
    def __init__(self, master, on_file_upload, on_theme_toggle, **kwargs):
        # Override colors for cute theme (Light, Dark)
        kwargs['fg_color'] = ("#FFE4E1", "#111111")
        super().__init__(master, **kwargs)
        
        self.on_file_upload = on_file_upload
        self.on_theme_toggle = on_theme_toggle

        # Title
        self.logo_label = ctk.CTkLabel(self, text="🎀 StatSheet 🎀\nAnalyzer", font=ctk.CTkFont(size=22, weight="bold"), text_color=("#000000", "#FFB6C1"))
        self.logo_label.pack(padx=20, pady=(30, 20))

        # Upload Button
        self.upload_btn = ctk.CTkButton(
            self, text="Upload Data File ✨", 
            command=self._upload_file_event,
            fg_color=("#FF69B4", "#FFB6C1"), 
            text_color=("#FFFFFF", "#000000"),
            hover_color=("#FF1493", "#FF69B4"),
            font=ctk.CTkFont(weight="bold")
        )
        self.upload_btn.pack(padx=20, pady=20, fill="x")

        self.file_label = ctk.CTkLabel(self, text="No file selected", font=ctk.CTkFont(size=12), text_color=("#000000", "#FF69B4"))
        self.file_label.pack(padx=20, pady=(0, 20))

        # Separator (Spacer)
        self.spacer = ctk.CTkLabel(self, text="")
        self.spacer.pack(expand=True, fill="both")

        # Theme Switch
        self.appearance_mode_label = ctk.CTkLabel(self, text="Appearance Mode:", anchor="w", text_color=("#000000", "#FFB6C1"))
        self.appearance_mode_label.pack(padx=20, pady=(10, 0))
        
        self.appearance_mode_optionemenu = ctk.CTkOptionMenu(
            self, values=["System", "Light", "Dark"],
            command=self._change_appearance_mode_event,
            fg_color=("#FFFFFF", "#1a1a1a"),
            button_color=("#FF69B4", "#FFB6C1"),
            button_hover_color=("#FF1493", "#FF69B4"),
            text_color=("#000000", "#FFB6C1")
        )
        self.appearance_mode_optionemenu.pack(padx=20, pady=(10, 20))
        self.appearance_mode_optionemenu.set("Dark")

    def _upload_file_event(self):
        file_path = filedialog.askopenfilename(
            title="Select a spreadsheet file",
            filetypes=[
                ("Excel files", "*.xlsx;*.xls"),
                ("CSV files", "*.csv"),
                ("All files", "*.*")
            ]
        )
        if file_path:
            filename = os.path.basename(file_path)
            self.file_label.configure(text=filename)
            self.on_file_upload(file_path)

    def _change_appearance_mode_event(self, new_appearance_mode: str):
        self.on_theme_toggle(new_appearance_mode)

