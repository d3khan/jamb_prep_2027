import re, glob
files = glob.glob('jamb_textbook_bundle/topics/*.html')
bad = 0
nofigure = 0
for f in sorted(files):
    text = open(f, encoding='utf-8').read()
    if 'class="lesson"' not in text or 'class="lesson-step"' not in text:
        bad += 1; print('NOT restructured:', f)
    if not text.rstrip().endswith('</html>'):
        bad += 1; print('NO closing:', f)
    if '<script src="../topics.js">' not in text:
        bad += 1; print('NO topics.js:', f)
    if '<script src="../app.js">' not in text:
        bad += 1; print('NO app.js:', f)
    figs = len(re.findall(r'<figure\b', text))
    if figs == 0:
        nofigure += 1
print('total:', len(files), 'structural problems:', bad, 'zero-figure topics:', nofigure)
