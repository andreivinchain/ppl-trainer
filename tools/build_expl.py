"""Inject explanations.json into index.html between the EXPL markers."""
import json, sys, os
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = os.path.join(root, 'index.html')
E = json.load(open(os.path.join(root, 'explanations.json'), encoding='utf-8'))
s = open(P, encoding='utf-8').read()
a, b = '/*EXPL-START*/', '/*EXPL-END*/'
i, j = s.index(a) + len(a), s.index(b)
s = s[:i] + 'const EXPL=' + json.dumps(E, ensure_ascii=False, separators=(',', ':')) + ';' + s[j:]
open(P, 'w', encoding='utf-8').write(s)
print('explanations:', len(E))
