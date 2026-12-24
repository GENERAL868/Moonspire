import sys,re,glob,os
os.chdir(os.path.dirname(os.path.abspath(__file__))); os.makedirs('app/src/com/midnight/hours',exist_ok=True)
VERSION=open('VERSION').read().strip(); CODE=VERSION.replace('.','')
PICTURES='--pictures' in sys.argv   # also cuts the pictures again out of art/, once art/scenes.py and art/fx.py have drawn them
class Frames(dict):
    def __missing__(s,n): return len(glob.glob(R+'drawable-nodpi/%s_a*.png'%n))
AN=Frames()
from PIL import Image,ImageDraw
R='app/res/'; I=dict(clock=170,street=95,bottles=150,rose=140,gate=220,card1=140,card2=140,card3=140,gazette=170,bridge=150,carriage=130,candles=110)
D=[l.split(None,5) for l in open('art/spec.txt') if l.startswith('D ')]
A='xmlns:android="http://schemas.android.com/apk/res/android"'; F='android:layout_width="match_parent" android:layout_height="match_parent"'
X='<?xml version="1.0" encoding="utf-8"?>\n'
for _,n,w,h,c,name in D:
    w,h=int(w),int(h)
    if PICTURES: im=Image.open('art/out/%s.jpg'%n).convert('RGB').resize((w,h)); m=Image.new('L',(w*2,h*2),0); ImageDraw.Draw(m).rounded_rectangle((0,0,w*2-1,h*2-1),(100 if c!='2' else 90),fill=255); im.putalpha(m.resize((w,h),Image.LANCZOS)); im.save(R+'drawable-nodpi/bg_%s.webp'%n,quality=88,method=5)
    if PICTURES: mm=im.getchannel('A').resize((w//2,h//2))
    for f in glob.glob(R+'drawable-nodpi/%s_[af]*.png'%n) if PICTURES else ():   # effects stay inside the round corners
        o=Image.open(f).convert('RGBA'); from PIL import ImageChops; o.putalpha(ImageChops.multiply(o.getchannel('A'),mm)); o.quantize(96,method=2).save(f)
    if PICTURES: Image.open('art/pv/%s.jpg'%n).save(R+'drawable-nodpi/pv_%s.jpg'%n,quality=86)
    iv=lambda s,i='':'<ImageView %s %s android:scaleType="fitXY" %s/>\n'%(i,F,'android:src="@drawable/%s"'%s if s else '')
    x=X+'<FrameLayout %s android:id="@+id/root" %s android:layoutDirection="ltr">\n'%(A,F)+iv('bg_'+n)
    if n=='clock': x+='<FrameLayout android:id="@+id/dialbox" %s><AnalogClock %s android:dial="@drawable/dial" android:hand_hour="@drawable/hour" android:hand_minute="@drawable/minute"/></FrameLayout>\n'%(F,F)
    x+='<ViewFlipper android:id="@+id/amb" %s android:autoStart="true" android:flipInterval="%d">\n'%(F,I[n])+''.join(iv('%s_a%02d'%(n,i)) for i in range(AN[n]))+'</ViewFlipper>\n'
    x+=iv('','android:id="@+id/words"')
    if n!='clock': x+='<FrameLayout android:id="@+id/timebox" %s><TextClock android:id="@+id/time" android:layout_width="wrap_content" android:layout_height="wrap_content" android:layout_gravity="center" android:gravity="center" android:includeFontPadding="false" android:singleLine="true" android:fontFamily="serif" android:textStyle="bold" android:format12Hour="h:mm" android:format24Hour="H:mm"/></FrameLayout>\n'%F
    x+='<ViewFlipper android:id="@+id/fx" %s>\n<TextView %s/>\n'%(F,F)+''.join(iv('%s_f%02d'%(n,i)) for i in range(8))+'</ViewFlipper>\n'
    says=['ضربة','الموسيقى','التصميم التالي','تحديث الطقس','الإعدادات']
    for i in range(5): x+='<FrameLayout android:id="@+id/z%d" %s><TextView android:id="@+id/b%d" %s android:contentDescription="%s"/></FrameLayout>\n'%(i,F,i,F,says[i])
    open(R+'layout/w_%s.xml'%n,'w').write(x+'</FrameLayout>\n')
    mw,mh=((250,110),(250,250),(250,40))[int(c)]; cw,ch=((4,2),(4,4),(4,1))[int(c)]
    open(R+'xml/i_%s.xml'%n,'w').write(X+'<appwidget-provider %s android:minWidth="%ddp" android:minHeight="%ddp" android:minResizeWidth="180dp" android:minResizeHeight="%ddp" android:updatePeriodMillis="1800000" android:initialLayout="@layout/w_%s" android:previewImage="@drawable/pv_%s" android:resizeMode="horizontal|vertical" android:widgetCategory="home_screen"/>\n'%(A,mw,mh,min(mh,90),n,n))
    open('app/src/com/midnight/hours/W_%s.java'%n,'w').write('package com.midnight.hours;\npublic class W_%s extends Base { public W_%s() { super("%s"); } }\n'%(n,n,n))
open(R+'values/s.xml','w').write(X+'<resources><string name="app">منتصف الليل</string><style name="T" parent="@android:style/Theme.Material.NoActionBar"><item name="android:colorAccent">#E8A058</item><item name="android:statusBarColor">#0C0A10</item><item name="android:navigationBarColor">#0C0A10</item><item name="android:windowBackground">@color/g</item></style><color name="g">#0C0A10</color></resources>')
if PICTURES:
  b=Image.open('art/out/bridge.jpg').crop((200,100,800,700)).resize((432,432),Image.LANCZOS); m=Image.new('L',(864,864),0); ImageDraw.Draw(m).ellipse((0,0,863,863),fill=255); b.putalpha(m.resize((432,432))); b.save(R+'drawable-nodpi/ic.png')
  n=Image.new('RGBA',(96,96)); d=ImageDraw.Draw(n); d.ellipse((14,60,42,84),fill='white'); d.ellipse((56,52,84,76),fill='white'); d.polygon([(36,20),(84,10),(84,64),(76,64),(76,28),(42,35),(42,72),(36,72)],fill='white'); n.save(R+'drawable-nodpi/note.png')
rc=''.join('<receiver android:name=".W_%s" android:label="%s" android:exported="true"><intent-filter><action android:name="android.appwidget.action.APPWIDGET_UPDATE"/></intent-filter><meta-data android:name="android.appwidget.provider" android:resource="@xml/i_%s"/></receiver>\n'%(d[1],d[5].strip(),d[1]) for d in D)
open('app/AndroidManifest.xml','w').write(X+'''<manifest %s package="com.midnight.hours" android:versionCode="@CODE@" android:versionName="@VERSION@">
<uses-sdk android:minSdkVersion="23" android:targetSdkVersion="33"/>
<uses-permission android:name="android.permission.INTERNET"/><uses-permission android:name="android.permission.ACCESS_NETWORK_STATE"/>
<uses-permission android:name="android.permission.FOREGROUND_SERVICE"/><uses-permission android:name="android.permission.WAKE_LOCK"/>
<uses-permission android:name="android.permission.POST_NOTIFICATIONS"/><uses-permission android:name="android.permission.RECEIVE_BOOT_COMPLETED"/>
<application android:label="@string/app" android:icon="@drawable/ic" android:theme="@style/T" android:allowBackup="false" android:supportsRtl="true">
<activity android:name=".Home" android:exported="true" android:windowSoftInputMode="adjustResize"><intent-filter><action android:name="android.intent.action.MAIN"/><category android:name="android.intent.category.LAUNCHER"/></intent-filter></activity>
<receiver android:name=".Act" android:exported="false"/>
<service android:name=".Music" android:exported="false"/>
<service android:name=".Job" android:exported="true" android:permission="android.permission.BIND_JOB_SERVICE"/>
%s</application></manifest>'''.replace('@CODE@',CODE).replace('@VERSION@',VERSION)%(A,rc))
