import os; os.chdir(os.path.dirname(os.path.abspath(__file__))); VERSION=open('VERSION').read().strip()
import os
from PIL import Image
R='app/res/'; X='<?xml version="1.0" encoding="utf-8"?>\n'; A='xmlns:android="http://schemas.android.com/apk/res/android"'; F='android:layout_width="match_parent" android:layout_height="match_parent"'
for d in 'layout xml values drawable mipmap-anydpi-v26'.split(): os.makedirs(R+d,exist_ok=True)
def w(p,s): open(p,'w').write(X+s)
for n,c,ms in(('flame',10,90),('bell',12,85),('raven',8,70)): w(R+'drawable/move_%s.xml'%n,'<animation-list %s android:oneshot="false">%s</animation-list>'%(A,''.join('<item android:drawable="@drawable/%s%d" android:duration="%d"/>'%(n,i,ms) for i in range(c))))
bar=lambda i,n:'<FrameLayout android:id="@+id/%s" %s android:visibility="gone"><ProgressBar %s android:indeterminate="true" android:indeterminateOnly="true" android:indeterminateDrawable="@drawable/move_%s" android:indeterminateDuration="900" android:minWidth="1dp" android:minHeight="1dp" android:maxWidth="4000dp" android:maxHeight="4000dp" android:importantForAccessibility="no"/></FrameLayout>\n'%(i,F,F,n)
w(R+'layout/w.xml','<FrameLayout %s android:id="@android:id/background" %s android:layoutDirection="ltr">\n<ImageView android:id="@+id/img" %s android:scaleType="fitXY"/>\n'%(A,F,F)+''.join(bar('f%d'%i,'flame') for i in range(7))+bar('bell','bell')+bar('raven','raven')+''.join('<FrameLayout android:id="@+id/z%d" %s android:visibility="gone"><TextView android:id="@+id/t%d" %s/></FrameLayout>\n'%(i,F,i,F) for i in range(12))+'</FrameLayout>')
w(R+'layout/wait.xml','<FrameLayout %s android:id="@android:id/background" %s android:background="@drawable/wait"><TextView android:layout_width="wrap_content" android:layout_height="wrap_content" android:layout_gravity="center" android:text="@string/wait" android:textColor="#F1E7D2" android:textSize="16sp"/></FrameLayout>'%(A,F))
w(R+'drawable/wait.xml','<shape %s><solid android:color="#141C27"/><corners android:radius="26dp"/></shape>'%A)
w(R+'mipmap-anydpi-v26/ic.xml','<adaptive-icon %s><background android:drawable="@drawable/ic_bg"/><foreground android:drawable="@drawable/ic_fg"/></adaptive-icon>'%A)
import re
s=open('app/src/app/lastlantern/core/Art.java').read(); g=lambda n:re.findall(r'"([^"]+)"',re.search(n+r' = \{(.*?)\};',s)[1]); K,N,S=g('KEYS'),g('NAMES'),g('SAYS')
size=dict(lamp=(250,110),facade=(250,250),rose=(250,250),belfry=(250,40),stage=(250,110),ravens=(250,110),wheel=(250,250),candles=(110,110))
rc=''
for k,n,d in zip(K,N,S):
    a,b=size[k]; os.path.exists('png/pv_%s.png'%k) and Image.open('png/pv_%s.png'%k).save(R+'drawable-nodpi/pv_%s.webp'%k,quality=88,method=6)
    # widgetFeatures is newer than this SDK: build.py turns documentLaunchMode into it
    w(R+'xml/i_%s.xml'%k,'<appwidget-provider %s android:description="@string/d_%s" android:minWidth="%ddp" android:minHeight="%ddp" android:minResizeWidth="40dp" android:minResizeHeight="40dp" android:updatePeriodMillis="1800000" android:initialLayout="@layout/wait" android:previewImage="@drawable/pv_%s" android:resizeMode="horizontal|vertical" android:widgetCategory="home_screen" android:configure="app.lastlantern.Pick" android:documentLaunchMode="intoExisting"/>'%(A,k,a,b,k))
    open('app/src/app/lastlantern/W_%s.java'%k,'w').write('package app.lastlantern;\npublic class W_%s extends Base { public W_%s() { super("%s"); } }\n'%(k,k,k))
    rc+='<receiver android:name=".W_%s" android:label="@string/n_%s" android:exported="true"><intent-filter><action android:name="android.appwidget.action.APPWIDGET_UPDATE"/></intent-filter><meta-data android:name="android.appwidget.provider" android:resource="@xml/i_%s"/></receiver>\n'%(k,k,k)
w(R+'values/s.xml','<resources><string name="app">آخر قنديل</string><string name="wait">آخر قنديل</string>'+''.join('<string name="n_%s">%s</string><string name="d_%s">%s</string>'%(k,n,k,d) for k,n,d in zip(K,N,S))+'<color name="bg">#0C1119</color><style name="T" parent="@android:style/Theme.Material.NoActionBar"><item name="android:colorAccent">#F2B65C</item><item name="android:statusBarColor">#0C1119</item><item name="android:navigationBarColor">#0C1119</item><item name="android:windowBackground">@color/bg</item></style></resources>')
P=''.join('<uses-permission android:name="android.permission.%s"/>'%p for p in 'INTERNET ACCESS_NETWORK_STATE FOREGROUND_SERVICE FOREGROUND_SERVICE_MEDIA_PLAYBACK WAKE_LOCK POST_NOTIFICATIONS RECEIVE_BOOT_COMPLETED USE_EXACT_ALARM ACCESS_COARSE_LOCATION'.split())
open('app/AndroidManifest.xml','w').write(X+'''<manifest %s package="app.lastlantern" android:versionCode="@CODE@" android:versionName="@VERSION@">
<uses-sdk android:minSdkVersion="26" android:targetSdkVersion="35"/>
%s<uses-permission android:name="android.permission.SCHEDULE_EXACT_ALARM" android:maxSdkVersion="32"/>
<application android:name=".App" android:label="@string/app" android:icon="@mipmap/ic" android:theme="@style/T" android:allowBackup="false" android:supportsRtl="true" android:hardwareAccelerated="true">
<activity android:name=".Home" android:exported="true" android:launchMode="singleTask" android:windowSoftInputMode="adjustResize"><intent-filter><action android:name="android.intent.action.MAIN"/><category android:name="android.intent.category.LAUNCHER"/></intent-filter></activity>
<activity android:name=".Pick" android:exported="true"><intent-filter><action android:name="android.appwidget.action.APPWIDGET_CONFIGURE"/></intent-filter></activity>
<receiver android:name=".Act" android:exported="false"/>
<receiver android:name=".Boot" android:exported="false"><intent-filter><action android:name="android.intent.action.BOOT_COMPLETED"/><action android:name="android.intent.action.MY_PACKAGE_REPLACED"/><action android:name="android.intent.action.TIME_SET"/><action android:name="android.intent.action.TIMEZONE_CHANGED"/></intent-filter></receiver>
<service android:name=".Music" android:exported="false" android:initOrder="2"/>
<service android:name=".Clock" android:exported="true" android:permission="android.permission.BIND_JOB_SERVICE"/>
%s</application></manifest>'''.replace('@CODE@',VERSION.replace('.','')).replace('@VERSION@',VERSION)%(A,P,rc))
open('app/src/app/lastlantern/Boot.java','w').write('''package app.lastlantern;
import android.content.*;
/** Hears the system: a start of the phone, a changed clock, an update of the app. */
public class Boot extends BroadcastReceiver {
    private static final java.util.List<String> KNOWN = java.util.Arrays.asList(Intent.ACTION_BOOT_COMPLETED, Intent.ACTION_MY_PACKAGE_REPLACED, Intent.ACTION_TIME_CHANGED, Intent.ACTION_TIMEZONE_CHANGED);

    @Override public void onReceive(Context c, Intent i) {
        if (!KNOWN.contains(i.getAction())) return;
        c.sendBroadcast(new Intent(c, Act.class).setAction("system").addFlags(Intent.FLAG_RECEIVER_FOREGROUND));
    }
}
''')
