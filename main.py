import re
import tkinter as tk
from decimal import Decimal
from tkinter import messagebox

# Metric system prefixes: symbol -> power of ten (relative to the meter).
# Symbols are case-sensitive: "m" is milli but "M" is mega, "p" is pico but "P" is peta.
# Ordered smallest to largest, which is also the order of the output-unit menu.
PREFIXES = {
    "y": -24,        # yocto
    "z": -21,        # zepto
    "a": -18,        # atto
    "f": -15,        # femto
    "p": -12,        # pico
    "n": -9,         # nano
    "µ": -6,    # micro (µ)
    "m": -3,         # milli
    "c": -2,         # centi
    "d": -1,         # deci
    "": 0,           # (none) -> plain meter
    "da": 1,         # deka
    "h": 2,          # hecto
    "k": 3,          # kilo
    "M": 6,          # mega
    "G": 9,          # giga
    "T": 12,         # tera
    "P": 15,         # peta
    "E": 18,         # exa
    "Z": 21,         # zetta
    "Y": 24,         # yotta
}

# Easier-to-type spellings of micro: "u" (plain keyboard) and the Greek letter mu.
PREFIX_ALIASES = {"u": "µ", "μ": "µ"}

OUTPUT_UNITS = [prefix + "m" for prefix in PREFIXES]

# A number (optionally with a decimal point / exponent like 1e3), then the unit.
LENGTH_PATTERN = re.compile(r"^\s*([+-]?(?:\d+\.?\d*|\.\d+)(?:[eE][+-]?\d+)?)\s*(\S+)\s*$")

def unit_exponent(unit: str) -> int:
    """Return the power of ten, relative to the meter, for a unit like 'mm', 'km' or 'µm'."""
    if not unit.endswith("m"):
        raise ValueError(f"Unknown unit '{unit}': units end in 'm' (meter), e.g. mm, cm, km.")
    prefix = unit[:-1]
    prefix = PREFIX_ALIASES.get(prefix, prefix)
    if prefix not in PREFIXES:
        raise ValueError(f"Unknown metric prefix '{prefix}' in '{unit}' (prefixes are case-sensitive).")
    return PREFIXES[prefix]

def parse_length(value: str) -> Decimal:
    """Convert input like '10mm', '14cm', '2m' or '3.5Gm' into meters."""
    match = LENGTH_PATTERN.match(value) #all code made by Joel or ThatOneDev-studio
    if not match:
        raise ValueError("Please enter a number followed by a unit, e.g. 10cm.")
    number, unit = match.groups()
    return Decimal(number).scaleb(unit_exponent(unit))

def compute_area(base: str, height: str, unit_out: str) -> tuple[Decimal, str]:
    """Return (area, unit label) of a triangle, with the area in the requested squared unit."""
    area_m2 = parse_length(base) * parse_length(height) / 2
    # Squared units scale by the square of the prefix: 1 km² = (10³)² m².
    area = area_m2.scaleb(-2 * unit_exponent(unit_out))
    return area, f"{unit_out}²"

def format_area(area: Decimal) -> str:
    """Show ordinary-sized results as plain numbers and huge/tiny ones in scientific notation."""
    if area == 0:
        return "0"
    if -6 <= area.adjusted() < 15:
        text = format(area, "f")
        return text.rstrip("0").rstrip(".") if "." in text else text
    return format(area, ".15g")

def calculate_area():
    try:
        area, unit_str = compute_area(base_entry.get(), height_entry.get(), unit_var.get())
        result_label.config(text=f"Area: {format_area(area)} {unit_str}")

    except Exception:
        messagebox.showerror("Error", "Invalid input. Please check your values and units.")

if __name__ == "__main__":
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
    tk.OptionMenu(root, unit_var, *OUTPUT_UNITS).pack()

    calc_button = tk.Button(root, text="Calculate Area", command=calculate_area).pack(pady=10)

    result_label = tk.Label(root, text="Area: ")

    result_label.pack()

    root.mainloop()
