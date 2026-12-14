"""Generuje warianty strony głównej z szablonów w tym katalogu.
Uruchomienie z katalogu repozytorium:  python3 zrodla/build.py [a|b|c|d ...]"""
import importlib, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from wspolne import ROOT
WARIANTY = {'a':'a_kancelaria','b':'b_editorial','c':'c_ciemny','d':'d_struktura'}
for k in (sys.argv[1:] or WARIANTY):
    mod = importlib.import_module(WARIANTY[k])
    html = mod.build()
    out = os.path.join(ROOT, WARIANTY[k].replace('_','-') + '.html')
    open(out, 'w').write(html)
    print('zapisano', os.path.relpath(out, ROOT), len(html)//1024, 'KB')
