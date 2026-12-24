"""Builds the app: python3 build.py            signed with a debug key that it makes
               python3 build.py --unsigned   for the release workflow, which signs it later"""
import glob,os,shutil,struct,subprocess,sys,zipfile
os.chdir(os.path.dirname(os.path.abspath(__file__)))
NAME='Midnight-Hours'; VERSION=open('VERSION').read().strip(); J='/usr/lib/android-sdk/platforms/android-23/android.jar'; DAY=(2026,1,1,0,0,0)
def run(*c):
    r=subprocess.run(c,capture_output=True,text=True)
    if r.returncode: sys.exit('FAILED '+' '.join(c)[:90]+'\n'+(r.stdout+r.stderr)[-5000:])
    return r.stdout
print(run(sys.executable,'gen.py'),end=''); shutil.rmtree('bin',ignore_errors=True); os.makedirs('bin/gen'); os.makedirs('bin/cls'); os.makedirs('dist',exist_ok=True)
run('aapt','package','-f','-m','-J','bin/gen','-M','app/AndroidManifest.xml','-S','app/res','-A','app/assets','-I',J,'-F','bin/a.apk')
java=sorted(glob.glob('app/src/**/*.java',recursive=True)+glob.glob('bin/gen/**/*.java',recursive=True))
run('javac','-nowarn','-Xlint:-options','-encoding','UTF-8','-source','8','-target','8','-bootclasspath',J,'-d','bin/cls',*java)
run('dalvik-exchange','--dex','--min-sdk-version=23','--output=bin/classes.dex','bin/cls')

# The same source always gives the same file: a fixed order and a fixed date
with zipfile.ZipFile('bin/a.apk') as z, zipfile.ZipFile('bin/b.apk','w') as o:
    def add(name,data,plain):
        n=zipfile.ZipInfo(name,DAY); n.external_attr=0o644<<16; n.compress_type=zipfile.ZIP_STORED if plain else zipfile.ZIP_DEFLATED; o.writestr(n,data)
    for e in sorted(z.infolist(),key=lambda e:(e.filename!='AndroidManifest.xml',e.filename)): add(e.filename,z.read(e),e.filename=='resources.arsc' or e.filename.endswith(('.ogg','.wav','.webp','.png','.jpg')))
    add('classes.dex',open('bin/classes.dex','rb').read(),False)
out=f'dist/{NAME}-{VERSION}'
if '--unsigned' in sys.argv: run('zipalign','-f','-p','4','bin/b.apk',out+'-unsigned.apk'); print(out+'-unsigned.apk'); sys.exit()
run('zipalign','-f','-p','4','bin/b.apk','bin/c.apk')
KEY=os.environ.get('MOONSPIRE_KEY','debug.jks'); os.environ.setdefault('MOONSPIRE_KEY_PASSWORD','android')   # a real key never belongs in the repository
if not os.path.exists(KEY): run('keytool','-genkeypair','-keystore',KEY,'-storepass:env','MOONSPIRE_KEY_PASSWORD','-keypass:env','MOONSPIRE_KEY_PASSWORD','-alias','k','-keyalg','RSA','-keysize','3072','-validity','12000','-dname','CN=Moonspire debug')
run('apksigner','sign','--ks',KEY,'--ks-pass','env:MOONSPIRE_KEY_PASSWORD','--out',out+'.apk','bin/c.apk'); run('apksigner','verify',out+'.apk'); print(out+'.apk')
