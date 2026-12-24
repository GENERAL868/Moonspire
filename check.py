"""Opens the built app and looks for what would only show on a phone: python3 check.py <apk>"""
import os,re,sys,zipfile,glob
try:
    from loguru import logger; logger.remove()
except ImportError: pass
from androguard.core.axml import AXMLPrinter
from androguard.core.dex import DEX
PACKAGE='com.midnight.hours'
z=zipfile.ZipFile(sys.argv[1]); bad=[]; xml=AXMLPrinter(z.read('AndroidManifest.xml')).get_xml().decode(); d=DEX(z.read('classes.dex')); mine={c.get_name()[1:-1] for c in d.get_classes()}
version=open('VERSION').read().strip()
if 'versionName="%s"'%version not in xml: bad.append('the manifest has another version than VERSION')
platform={n[:-6] for n in zipfile.ZipFile('/usr/lib/android-sdk/platforms/android-23/android.jar').namelist() if n.endswith('.class')}
for t in sorted({x.lstrip('[')[1:-1] for x in d.get_strings() if re.fullmatch(r'\[*L[\w/$]+;',x)}):
    if t not in mine and t not in platform and not t.startswith('dalvik/annotation/'): bad.append('no such class: '+t)
for n in set(re.findall(r'android:name="\.(\w+)"',xml)):
    if PACKAGE.replace('.','/')+'/'+n not in mine: bad.append('declared but missing: '+n)
for i in z.infolist():
    if i.filename.endswith(('.ogg','.wav','.arsc')) and i.compress_type: bad.append('must be stored as it is: '+i.filename)
    if i.filename.endswith(('.jks','.keystore','.pem')): bad.append('a key in the app: '+i.filename)
if z.testzip(): bad.append('damaged: '+z.testzip())
print('\n'.join(bad) or 'Fine: %d classes, %d files'%(len(mine),len(z.namelist()))); sys.exit(bool(bad))
