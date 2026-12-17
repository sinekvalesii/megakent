# Kaynaktan oynanabilir index.html üretir: python3 build.py
import os
d=os.path.dirname(os.path.abspath(__file__))
s=open(os.path.join(d,'src.html'),encoding='utf-8').read()
s=s.replace('__DISTRICTS__',open(os.path.join(d,'districts.json'),encoding='utf-8').read())
s=s.replace('__THREE__','https://cdn.jsdelivr.net/npm/three@0.170.0/build/three.module.js').replace('__ADDONS__','https://cdn.jsdelivr.net/npm/three@0.170.0/examples/jsm/')
open(os.path.join(d,'..','index.html'),'w',encoding='utf-8').write(s)
print('index.html güncellendi')
