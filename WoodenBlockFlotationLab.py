import tkinter as tk


class WoodenBlockFlotationLab(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Wooden Block Flotation Lab [Python Tkinter]")
        self.geometry("840x520")
        self.configure(bg="#F0F4F8")
        self.resizable(False, False)

        self.material = tk.StringVar(value="Wood (Density 0.6)")

        self._build_ui()
        self._redraw_canvas()

    def _build_ui(self):
        header = tk.Frame(self, bg="#F0F4F8")
        header.pack(fill=tk.X, padx=24, pady=(20, 10))

        tk.Label(header, text="Wooden Block Flotation Lab",
                 font=("Segoe UI", 16, "bold"), fg="#1E293B", bg="#F0F4F8").pack(anchor="w")
        tk.Label(header,
                 text="Select different material blocks to observe immersion depth and buoyancy physics.",
                 font=("Segoe UI", 10), fg="#64748B", bg="#F0F4F8").pack(anchor="w")

        workspace = tk.Frame(self, bg="#F0F4F8")
        workspace.pack(fill=tk.BOTH, expand=True, padx=24, pady=(0, 10))

        container = tk.Frame(workspace, bg="white", relief=tk.SOLID, bd=1)
        container.pack(side=tk.LEFT, padx=(0, 16), pady=10)

        self.canvas = tk.Canvas(container, width=440, height=360, bg="#FFFFFF", highlightthickness=0)
        self.canvas.pack(padx=12, pady=12)

        right_panel = tk.Frame(workspace, bg="white", relief=tk.SOLID, bd=1, width=300)
        right_panel.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, pady=10)
        right_panel.pack_propagate(False)

        tk.Label(right_panel, text="Material Selector",
                 font=("Segoe UI", 11, "bold"), fg="#1E293B", bg="white").pack(anchor="w", padx=16, pady=16)

        mats = ["Cork (Density 0.2)", "Wood (Density 0.6)", "Iron (Density 7.8)"]
        for m in mats:
            tk.Radiobutton(right_panel, text=m, variable=self.material, value=m,
                           command=self._redraw_canvas,
                           bg="white", font=("Segoe UI", 9)).pack(anchor="w", padx=16, pady=4)

        self.status_lbl = tk.Label(right_panel, text="Status: Ready.",
                                   font=("Segoe UI", 9, "bold"), fg="#3B82F6", bg="white",
                                   wraplength=260, justify="left")
        self.status_lbl.pack(anchor="w", padx=16, pady=15)

    def _redraw_canvas(self):
        c = self.canvas
        c.delete("all")

        mat = self.material.get()

        # Water tank
        c.create_rectangle(0, 160, 440, 360, fill="#E0F2FE", outline="")

        if "Cork" in mat:
            by = 130  # Floats high
            self.status_lbl.config(text="Cork floats high due to low density (0.2).", fg="#10B981")
        elif "Wood" in mat:
            by = 175  # Partly submerged
            self.status_lbl.config(text="Wood floats partially submerged (Density 0.6).", fg="#10B981")
        else:
            by = 310  # Sinks to bottom
            self.status_lbl.config(text="Iron sinks completely to the bottom (Density 7.8).", fg="#EF4444")

        # Block
        c.create_rectangle(180, by, 260, by + 60, fill="#B45309", outline="")


if __name__ == "__main__":
    WoodenBlockFlotationLab().mainloop()
