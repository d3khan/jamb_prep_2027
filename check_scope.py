import re, glob
files = glob.glob('jamb_textbook_bundle/topics/*.html')
mc_topics = []
minicheck_topics = []
for f in sorted(files):
    text=open(f,encoding='utf-8').read()
    if 'JAMB.mcq' in text:
        mc_topics.append(f)
    ids = re.findall(r'id="(mini-check-\d+)"', text)
    if ids:
        minicheck_topics.append((f, ids))
print('topics with JAMB.mcq:', len(mc_topics), '/', len(files))
print('topics with mini-check containers:', len(minicheck_topics))
for f, ids in minicheck_topics[:10]:
    print('  ', f, ids)
print('...')
