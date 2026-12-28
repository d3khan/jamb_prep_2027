import re
for f in ['math_01_number_bases_modular_arithmetic.html','math_02_fractions_decimals_approx_percentages.html','math_03_indices_logarithms_surds.html','math_04_sets_venn_diagrams.html']:
    text=open('jamb_textbook_bundle/topics/'+f,encoding='utf-8').read()
    mc='JAMB.mcq' in text
    mc1='id="mini-check-1"' in text
    print(f,'JAMB.mcq=',mc,'mini-check-1=',mc1)
