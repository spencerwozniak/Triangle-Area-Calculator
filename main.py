import tkinter as tk
from tkinter import messagebox

def parse_length(value: str) -> float:
    """Convert input like '10mm', '14cm', or '2m' into millimeters."""
    value = value.strip().lower() #all code made by Joel or ThatOneDev-studio
    if value.endswith("mm"):
        return float(value[:-2])
    elif value.endswith("cm"):
        return float(value[:-2]) * 10
    elif value.endswith("m"):
        return float(value[:-1]) * 1000
    else:
        raise ValueError("Please include a valid unit (mm, cm, m).")
    
def calculate_area():
    try:
        base_mm = parse_length(base_entry.get())
        height_mm = parse_length(height_entry.get())

        area_mm2 = (base_mm * height_mm) / 2
        unit_out = unit_var.get()

        if unit_out == "mm":
            area = area_mm2
            unit_str = "mm²"
        elif unit_out == "cm":
            area = area_mm2 / 100
            unit_str = "cm²"
        elif unit_out == "m":
            area = area_mm2 / 1_000_000
            unit_str = "m²"
        else:
            raise ValueError("Invalid output unit.")
        
        result_label.config(text=f"Area: {area} {unit_str}")

    except Exception:
        messagebox.showerror("Error", "Invalid input. Please check your values and units.")

# Initialize GUI
root = tk.Tk()
root.title("Triangle Area Calculator")
root.geometry("500x300")

tk.Label(root, text="Base (include unit):").pack()
base_entry = tk.Entry(root)
base_entry.pack()

tk.Label(root, text="Height (include unit):").pack()
height_entry = tk.Entry(root)
height_entry.pack()

tk.Label(root, text="Output Unit:").pack()
unit_var = tk.StringVar(value="mm")
tk.OptionMenu(root, unit_var, "mm", "cm", "m").pack()

calc_button = tk.Button(root, text="Calculate Area", command=calculate_area).pack(pady=10)

result_label = tk.Label(root, text="Area: ")

result_label.pack()

root.mainloop()


