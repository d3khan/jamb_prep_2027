import re
text=open('jamb_textbook_bundle/topics/math_01_number_bases_modular_arithmetic.html',encoding='utf-8').read()
for m in re.finditer(r'<div[^>]*id="mini-check-\d+"[^>]*>(.*?)</div>',text,re.S):
    print('mini-check div content:',repr(m.group(1)[:80]))
print('---')
print('has topic-nav div:', '<div class="topic-nav"' in text)
print('script count:', len(re.findall(r'<script', text)))
