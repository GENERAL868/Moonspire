"""Tests every design on a desktop: python3 tools/gallery.py
Draws each one at hundreds of sizes, with and without weather, and stops at an error or a letter that
a font lacks. Then compares each with its picture in docs/gallery, so that a change nobody meant shows.
With --write, saves the pictures there instead. With --quick, skips the sizes."""
import json,os,subprocess,sys
from PIL import Image,ImageChops,ImageStat
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); G='docs/gallery/'
def java(*a): subprocess.run(['java','-cp','test/cls',*a],check=True)
import glob
subprocess.run([sys.executable,'tools/pictures.py'],check=True)
subprocess.run(['javac','-encoding','UTF-8','-d','test/cls',*glob.glob('test/*.java'),*glob.glob('app/src/app/lastlantern/core/*.java')],check=True)
if '--quick' not in sys.argv: java('Bench','sweep')
java('Pages','gallery'); keys=[d['key'] for d in json.load(open(G+'designs.json'))]; bad=[]
drawn={os.path.basename(f)[2:-4] for f in glob.glob('png/t_*.png')}
if drawn!=set(keys): bad.append('docs/gallery/designs.json and the app differ: '+' '.join(sorted(drawn^set(keys))))
os.makedirs('png/differences',exist_ok=True)
for k in sorted(drawn&set(keys)):
    new=Image.open('png/t_%s.png'%k).resize((600,350),Image.LANCZOS)
    if '--write' in sys.argv: new.save(G+k+'.webp',quality=84,method=6); continue
    flat=[]
    for i in(new,Image.open(G+k+'.webp')): b=Image.new('RGB',(600,350),'#14171E'); b.paste(i,(0,0),i.convert('RGBA')); flat.append(b.resize((150,88),Image.BOX))
    # a small patch that changed counts as much as the whole picture: 10 x 8 fields, the worst decides
    d=ImageChops.difference(*flat).convert('L'); worst=max(ImageStat.Stat(d.crop((x,y,x+15,y+11))).mean[0] for x in range(0,150,15) for y in range(0,88,11))
    if worst>9: bad.append('%s looks different now (%.0f)'%(k,worst)); o=Image.new('RGB',(1210,350)); o.paste(Image.open(G+k+'.webp').convert('RGB'),(0,0)); o.paste(new.convert('RGB'),(610,0)); o.save('png/differences/%s.png'%k)
print('\n'.join(bad) or 'Fine: %d designs'%len(keys))
if bad: sys.exit('If the change is meant: python3 tools/gallery.py --write, and commit docs/gallery')
