"""Unpacks the app's pictures for the desktop drawing: python3 tools/pictures.py"""
import glob,os
from PIL import Image
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); os.makedirs('png',exist_ok=True)
for f in glob.glob('app/res/drawable-nodpi/*.webp'):
    n=os.path.basename(f)[:-5]
    if not n.startswith('pv_'): Image.open(f).save('png/%s.png'%n)
