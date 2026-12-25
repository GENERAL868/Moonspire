"""Builds the app: python3 build.py            signed with a debug key that it makes
               python3 build.py --unsigned   for the release workflow, which signs it later"""
import glob,os,shutil,struct,subprocess,sys,zipfile
os.chdir(os.path.dirname(os.path.abspath(__file__)))
NAME='Last-Lantern'; VERSION=open('VERSION').read().strip(); J='/usr/lib/android-sdk/platforms/android-23/android.jar'; DAY=(2026,1,1,0,0,0)
def run(*c):
    r=subprocess.run(c,capture_output=True,text=True)
    if r.returncode: sys.exit('FAILED '+' '.join(c)[:90]+'\n'+(r.stdout+r.stderr)[-5000:])
    return r.stdout
print(run(sys.executable,'gen.py'),end=''); shutil.rmtree('bin',ignore_errors=True); os.makedirs('bin/gen'); os.makedirs('bin/cls'); os.makedirs('dist',exist_ok=True)
run('aapt','package','-f','-m','-J','bin/gen','-M','app/AndroidManifest.xml','-S','app/res','-A','app/assets','-I',J,'-F','bin/a.apk')
java=sorted(glob.glob('app/src/**/*.java',recursive=True)+glob.glob('bin/gen/**/*.java',recursive=True))
run('javac','-nowarn','-Xlint:-options','-encoding','UTF-8','-source','8','-target','8','-bootclasspath',J,'-d','bin/cls',*java)
run('dalvik-exchange','--dex','--min-sdk-version=26','--output=bin/classes.dex','bin/cls')
def patch(b,old,new,typ,val):
    """Gives an attribute that this SDK knows the number of a newer one, with its value."""
    b=bytearray(b); i=8; ids=[]; hit=0
    while i<len(b):
        t,h,n=struct.unpack_from('<HHI',b,i)
        if t==0x0180:
            for q in range((n-h)//4):
                v,=struct.unpack_from('<I',b,i+h+4*q); ids.append(v)
                if v==old: struct.pack_into('<I',b,i+h+4*q,new); ids[-1]=new
        if t==0x0102:
            st,sz,c=struct.unpack_from('<HHH',b,i+h+8); last=0
            for q in range(c):
                o=i+h+st+q*sz; nm,=struct.unpack_from('<I',b,o+4); k=ids[nm] if nm<len(ids) else 0
                if k: assert k>last,(hex(k),hex(last)); last=k
                if k==new: b[o+15]=typ; struct.pack_into('<I',b,o+16,val); hit+=1
        i+=n
    assert hit==1,hit; return bytes(b)
def newer(name,d):
    if name=='AndroidManifest.xml': return patch(d,0x0101001a,0x01010599,0x11,2)   # foregroundServiceType = mediaPlayback
    if name.startswith('res/xml/i_'): return patch(d,0x01010445,0x01010579,0x11,5)   # widgetFeatures: reconfigurable 1, configuration optional 4, hidden from the picker 2
    return d

# The same source always gives the same file: a fixed order and a fixed date
with zipfile.ZipFile('bin/a.apk') as z, zipfile.ZipFile('bin/b.apk','w') as o:
    def add(name,data,plain):
        n=zipfile.ZipInfo(name,DAY); n.external_attr=0o644<<16; n.compress_type=zipfile.ZIP_STORED if plain else zipfile.ZIP_DEFLATED; o.writestr(n,data)
    for e in sorted(z.infolist(),key=lambda e:(e.filename!='AndroidManifest.xml',e.filename)): add(e.filename,newer(e.filename,z.read(e)),e.filename=='resources.arsc' or e.filename.endswith(('.ogg','.wav','.webp','.png','.jpg')))
    add('classes.dex',open('bin/classes.dex','rb').read(),False)
out=f'dist/{NAME}-{VERSION}'
if '--unsigned' in sys.argv: run('zipalign','-f','-p','4','bin/b.apk',out+'-unsigned.apk'); print(out+'-unsigned.apk'); sys.exit()
run('zipalign','-f','-p','4','bin/b.apk','bin/c.apk')
KEY=os.environ.get('MOONSPIRE_KEY','debug.jks'); os.environ.setdefault('MOONSPIRE_KEY_PASSWORD','android')   # a real key never belongs in the repository
if not os.path.exists(KEY): run('keytool','-genkeypair','-keystore',KEY,'-storepass:env','MOONSPIRE_KEY_PASSWORD','-keypass:env','MOONSPIRE_KEY_PASSWORD','-alias','k','-keyalg','RSA','-keysize','3072','-validity','12000','-dname','CN=Moonspire debug')
run('apksigner','sign','--ks',KEY,'--ks-pass','env:MOONSPIRE_KEY_PASSWORD','--out',out+'.apk','bin/c.apk'); run('apksigner','verify',out+'.apk'); print(out+'.apk')
