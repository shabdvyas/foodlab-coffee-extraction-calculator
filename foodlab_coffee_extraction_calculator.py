BREWS = [  # name, dose g, beverage g, TDS %
    ("V60 morning", 15, 240, 1.32),
    ("French press", 30, 450, 1.45),
    ("Espresso double", 18, 36, 9.8),
    ("Cold brew conc.", 60, 420, 2.60),
    ("Weak office drip", 12, 260, 0.95),
    ("Bitter over-extract", 16, 235, 1.58),
]
IDEAL = {"filter": (1.15, 1.45, 18, 22), "espresso": (7.0, 12.0, 18, 22)}

def extraction(dose, beverage, tds_pct):
    return tds_pct / 100 * beverage / dose * 100  # % of coffee mass dissolved

def diagnose(name, dose, beverage, tds):
    ext = extraction(dose, beverage, tds)
    ratio = beverage / dose
    kind = "espresso" if ratio < 4 else "filter"
    tlo, thi, elo, ehi = IDEAL[kind]
    notes = []
    if ext < elo: notes.append("under-extracted (sour): grind finer / hotter water / longer time")
    elif ext > ehi: notes.append("over-extracted (bitter): grind coarser / shorter time")
    if tds < tlo: notes.append("weak: increase dose or reduce water")
    elif tds > thi: notes.append("strong: reduce dose or add water")
    if not notes: notes.append("in the ideal box - repeat this recipe")
    return ratio, ext, notes

def main():
    print(f"{'Brew':<22}{'Ratio':>7}{'TDS':>7}{'Extraction':>12}  Diagnosis")
    for name, dose, beverage, tds in BREWS:
        ratio, ext, notes = diagnose(name, dose, beverage, tds)
        print(f"{name:<22}1:{ratio:<5.1f}{tds:>6.2f}%{ext:>11.1f}%  {'; '.join(notes)}")
    print("\nIdeal filter box: TDS 1.15-1.45%, extraction 18-22%.")
    print("Extraction = TDS x beverage mass / dose. Strength and extraction")
    print("are independent: fix extraction with grind, strength with ratio.")

if __name__ == "__main__":
    main()
