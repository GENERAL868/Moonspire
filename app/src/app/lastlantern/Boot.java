package app.lastlantern;
import android.content.*;
/** Hears the system: a start of the phone, a changed clock, an update of the app. */
public class Boot extends BroadcastReceiver { @Override public void onReceive(Context c, Intent i) { c.sendBroadcast(new Intent(c, Act.class).setAction("system").addFlags(Intent.FLAG_RECEIVER_FOREGROUND)); } }
