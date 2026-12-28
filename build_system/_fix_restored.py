"""Fix off-by-one <title> and kicker numbers in the 4 restored physics files
(authored under the old numbering, renamed to canonical). Also confirms the
dispersion duplicate-div healing happens via apply_study_dates.py re-run."""
import pathlib

FIX = {
    "phys_14_wave_motion_sound_resonance": (13, 14),
    "phys_15_reflection_refraction_tir_lenses": (14, 15),
    "phys_16_dispersion_colour_em_spectrum": (15, 16),
    "phys_17_electrostatics_capacitors": (16, 17),
}

for name, (old, new) in FIX.items():
    p = pathlib.Path(f"jamb_textbook_bundle/topics/{name}.html")
    s = p.read_text(encoding="utf-8")
    b = s
    s = s.replace(f"<title>Physics {old} ", f"<title>Physics {new} ", 1)
    s = s.replace(f"Topic {old} of 23", f"Topic {new} of 23", 1)
    p.write_text(s, encoding="utf-8")
    print(f"{name}: changed={b != s}")