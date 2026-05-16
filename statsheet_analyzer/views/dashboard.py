import customtkinter as ctk
from tkinter import ttk
import pandas as pd

class Dashboard(ctk.CTkFrame):
    def __init__(self, master, on_column_select, on_export_pdf, on_export_csv, **kwargs):
        kwargs['fg_color'] = "transparent" # let master color shine
        super().__init__(master, **kwargs)
        
        self.on_column_select = on_column_select
        self.on_export_pdf = on_export_pdf
        self.on_export_csv = on_export_csv
        
        # Grid Configuration (Added row for title)
        self.grid_rowconfigure(0, weight=2) # Top area (Table + Column selector)
        self.grid_rowconfigure(1, weight=0) # Title
        self.grid_rowconfigure(2, weight=1) # Middle area (Stats Cards)
        self.grid_columnconfigure(0, weight=1)

        self._create_top_section()
        self._create_stats_section()

    def _create_top_section(self):
        self.top_frame = ctk.CTkFrame(self, fg_color=("#FFFFFF", "#1a1a1a"))
        self.top_frame.grid(row=0, column=0, padx=10, pady=10, sticky="nsew")
        self.top_frame.grid_columnconfigure(0, weight=3)
        self.top_frame.grid_columnconfigure(1, weight=1)
        self.top_frame.grid_rowconfigure(0, weight=1)

        # Treeview for data preview
        self.tree_frame = ctk.CTkFrame(self.top_frame, fg_color="transparent")
        self.tree_frame.grid(row=0, column=0, padx=5, pady=5, sticky="nsew")
        
        # Add scrollbars to treeview
        self.tree_scroll_y = ttk.Scrollbar(self.tree_frame, orient="vertical")
        self.tree_scroll_y.pack(side="right", fill="y")
        self.tree_scroll_x = ttk.Scrollbar(self.tree_frame, orient="horizontal")
        self.tree_scroll_x.pack(side="bottom", fill="x")

        # Style Treeview (using neutral colors that look okay in both modes, or let ttk handle it)
        style = ttk.Style()
        style.theme_use("default")
        # To truly support light/dark in ttk.Treeview we'd need dynamic updating, 
        # but setting a clean neutral look works well.
        style.configure("Treeview", rowheight=25, borderwidth=0)
        style.map('Treeview', background=[('selected', '#FF69B4')], foreground=[('selected', '#000000')])

        self.tree = ttk.Treeview(self.tree_frame, yscrollcommand=self.tree_scroll_y.set, xscrollcommand=self.tree_scroll_x.set)
        self.tree.pack(side="left", fill="both", expand=True)
        self.tree_scroll_y.config(command=self.tree.yview)
        self.tree_scroll_x.config(command=self.tree.xview)

        # Controls (Column Selection, Exports)
        self.controls_frame = ctk.CTkFrame(self.top_frame, fg_color="transparent")
        self.controls_frame.grid(row=0, column=1, padx=5, pady=5, sticky="nsew")
        
        self.col_label = ctk.CTkLabel(self.controls_frame, text="Select Numeric Column:", font=ctk.CTkFont(weight="bold"), text_color=("#000000", "#FFB6C1"))
        self.col_label.pack(padx=10, pady=(10, 5))
        
        self.nav_frame = ctk.CTkFrame(self.controls_frame, fg_color="transparent")
        self.nav_frame.pack(padx=10, pady=5, fill="x")
        
        self.prev_btn = ctk.CTkButton(
            self.nav_frame, text="<", width=30, command=self._prev_column, 
            fg_color=("#FF69B4", "#FFB6C1"), text_color=("#FFFFFF", "#000000"), hover_color=("#FF1493", "#FF69B4")
        )
        self.prev_btn.pack(side="left", padx=(0, 5))
        
        self.column_dropdown = ctk.CTkOptionMenu(
            self.nav_frame, values=["No Data"], command=self._column_selected,
            fg_color=("#FFE4E1", "#111111"), button_color=("#FF69B4", "#FFB6C1"), 
            button_hover_color=("#FF1493", "#FF69B4"), text_color=("#000000", "#FFB6C1")
        )
        self.column_dropdown.pack(side="left", fill="x", expand=True)

        self.next_btn = ctk.CTkButton(
            self.nav_frame, text=">", width=30, command=self._next_column, 
            fg_color=("#FF69B4", "#FFB6C1"), text_color=("#FFFFFF", "#000000"), hover_color=("#FF1493", "#FF69B4")
        )
        self.next_btn.pack(side="left", padx=(5, 0))

        # Info Label
        self.info_label = ctk.CTkLabel(self.controls_frame, text="Total Responses: 0\nShowing preview", font=ctk.CTkFont(size=12), text_color=("#000000", "#FFB6C1"))
        self.info_label.pack(padx=10, pady=10)

        # Spacer
        ctk.CTkLabel(self.controls_frame, text="").pack(expand=True, fill="both")

        # Export Buttons
        self.export_pdf_btn = ctk.CTkButton(
            self.controls_frame, text="Export PDF Report 📄", command=self.on_export_pdf,
            fg_color=("#FF69B4", "#FFB6C1"), text_color=("#FFFFFF", "#000000"), hover_color=("#FF1493", "#FF69B4"), font=ctk.CTkFont(weight="bold")
        )
        self.export_pdf_btn.pack(padx=10, pady=(10, 5), fill="x")
        
        self.export_csv_btn = ctk.CTkButton(
            self.controls_frame, text="Download Clean CSV 💾", command=self.on_export_csv,
            fg_color=("#FFFFFF", "#111111"), text_color=("#000000", "#FFB6C1"), hover_color=("#F0F0F0", "#2a2a2a"), border_color=("#FF69B4", "#FFB6C1"), border_width=1, font=ctk.CTkFont(weight="bold")
        )
        self.export_csv_btn.pack(padx=10, pady=5, fill="x")

    def _create_stats_section(self):
        self.stats_title_label = ctk.CTkLabel(self, text="Statistics for: -", font=ctk.CTkFont(size=18, weight="bold"), text_color=("#FF1493", "#FF69B4"))
        self.stats_title_label.grid(row=1, column=0, padx=15, pady=(5, 0), sticky="w")
        
        self.stats_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.stats_frame.grid(row=2, column=0, padx=10, pady=(0, 10), sticky="nsew")
        
        # Configure grid for 8 stats
        for i in range(4):
            self.stats_frame.grid_columnconfigure(i, weight=1)
        self.stats_frame.grid_rowconfigure(0, weight=1)
        self.stats_frame.grid_rowconfigure(1, weight=1)

        self.stat_vars = {}
        stat_names = ['Count', 'Mean', 'Median', 'Mode', 'Min', 'Max', 'Range', 'Variance', 'Std Dev']
        
        import tkinter as tk
        self.stat_labels = {}
        
        for i, name in enumerate(stat_names):
            row = i // 4
            col = i % 4
            if i == 8: # Put Std Dev in the middle of 3rd row or append to 2nd
                row = 1
                col = 4
                self.stats_frame.grid_columnconfigure(4, weight=1)
                
            card = ctk.CTkFrame(self.stats_frame, fg_color=("#FFFFFF", "#1a1a1a"), border_width=2, border_color=("#FF69B4", "#FFB6C1"))
            card.grid(row=row, column=col, padx=5, pady=5, sticky="nsew")
            
            title = ctk.CTkLabel(card, text=name, font=ctk.CTkFont(size=14, weight="bold"), text_color=("#000000", "#FFB6C1"))
            title.pack(pady=(15, 0))
            
            val_var = tk.StringVar(value="-")
            val_label = ctk.CTkLabel(card, textvariable=val_var, font=ctk.CTkFont(size=20, weight="bold"), text_color=("#FF1493", "#FFFFFF"))
            val_label.pack(pady=(5, 15))
            
            self.stat_labels[name] = val_var

    def update_data_table(self, df_preview, total_rows):
        # Clear existing
        for item in self.tree.get_children():
            self.tree.delete(item)
            
        if df_preview is not None and not df_preview.empty:
            cols = list(df_preview.columns)
            self.tree["columns"] = cols
            self.tree["show"] = "headings"
            
            for col in cols:
                self.tree.heading(col, text=col)
                self.tree.column(col, width=100)
                
            for index, row in df_preview.iterrows():
                self.tree.insert("", "end", values=list(row))
                
            self.info_label.configure(text=f"Total Responses: {total_rows}\nShowing preview (up to 100)")
        else:
            self.info_label.configure(text="No data loaded.")

    def update_columns(self, numeric_columns):
        if numeric_columns:
            self.column_dropdown.configure(values=numeric_columns)
            self.column_dropdown.set(numeric_columns[0])
            self._column_selected(numeric_columns[0])
        else:
            self.column_dropdown.configure(values=["No Numeric Data"])
            self.column_dropdown.set("No Numeric Data")
            self._clear_stats()

    def _column_selected(self, col_name):
        if col_name != "No Numeric Data":
            self.on_column_select(col_name)

    def _prev_column(self):
        opts = self.column_dropdown.cget("values")
        curr = self.column_dropdown.get()
        if curr in opts and len(opts) > 1:
            idx = opts.index(curr)
            new_idx = (idx - 1) % len(opts)
            self.column_dropdown.set(opts[new_idx])
            self._column_selected(opts[new_idx])

    def _next_column(self):
        opts = self.column_dropdown.cget("values")
        curr = self.column_dropdown.get()
        if curr in opts and len(opts) > 1:
            idx = opts.index(curr)
            new_idx = (idx + 1) % len(opts)
            self.column_dropdown.set(opts[new_idx])
            self._column_selected(opts[new_idx])

    def update_stats(self, stats_dict, col_name=None):
        if col_name:
            self.stats_title_label.configure(text=f"Statistics for: {col_name}")
        else:
            self.stats_title_label.configure(text="Statistics for: -")
            
        if stats_dict:
            for key, val in stats_dict.items():
                if key in self.stat_labels:
                    if isinstance(val, float):
                        self.stat_labels[key].set(f"{val:.4f}")
                    else:
                        self.stat_labels[key].set(str(val))
        else:
            self._clear_stats()

    def _clear_stats(self):
        for val_var in self.stat_labels.values():
            val_var.set("-")

    def update_charts(self, col_data, col_name):
        # Placeholder for backwards compatibility, does nothing now
        pass
