package app.lastlantern;
import android.content.*;
/** Hears the system: a start of the phone, a changed clock, an update of the app. */
public class Boot extends BroadcastReceiver {
    private static final java.util.List<String> KNOWN = java.util.Arrays.asList(Intent.ACTION_BOOT_COMPLETED, Intent.ACTION_MY_PACKAGE_REPLACED, Intent.ACTION_TIME_CHANGED, Intent.ACTION_TIMEZONE_CHANGED);

    @Override public void onReceive(Context c, Intent i) {
        if (!KNOWN.contains(i.getAction())) return;
        c.sendBroadcast(new Intent(c, Act.class).setAction("system").addFlags(Intent.FLAG_RECEIVER_FOREGROUND));
    }
}
