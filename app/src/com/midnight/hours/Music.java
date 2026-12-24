package com.midnight.hours;
import android.app.*; import android.content.*; import android.media.*; import android.net.Uri; import android.os.*; import java.lang.reflect.*;
/** The music. It plays on with the app closed, and each widget and the notice can stop it. */
public class Music extends Service implements AudioManager.OnAudioFocusChangeListener {
    static volatile boolean on; static final String[] NAMES = { "قداس الرماد", "الصندوق المكسور", "المطاردة" };
    private MediaPlayer p; private boolean duck;
    static Intent to(Context c, String what) { return new Intent(c, Music.class).setAction(what); }
    static void send(Context c, String what) { try { if (Build.VERSION.SDK_INT >= 26) Context.class.getMethod("startForegroundService", Intent.class).invoke(c, to(c, what)); else c.startService(to(c, what)); } catch (Exception e) { android.util.Log.w("midnight", e); } }
    static PendingIntent pending(Context c, String what) {
        int f = PendingIntent.FLAG_UPDATE_CURRENT | PendingIntent.FLAG_IMMUTABLE, n = what.length() + 100;
        if (Build.VERSION.SDK_INT >= 26) try { return (PendingIntent) PendingIntent.class.getMethod("getForegroundService", Context.class, int.class, Intent.class, int.class).invoke(null, c, n, to(c, what), f); } catch (Exception e) { android.util.Log.w("midnight", e); }
        return PendingIntent.getService(c, n, to(c, what), f);
    }
    static String name(Context c) { int t = Store.p(c).getInt("track", 0); return t < 3 ? NAMES[t] : Store.p(c).getString("ownName", "ملفي"); }
    @Override public IBinder onBind(Intent i) { return null; }
    @Override public int onStartCommand(Intent i, int f, int n) {
        String w = i == null || i.getAction() == null ? "stop" : i.getAction(); startForeground(5, note());   // the system wants the notice first, each time
        if (w.equals("skip")) Store.p(this).edit().putInt("track", (Store.p(this).getInt("track", 0) + 1) % (Store.p(this).getString("own", null) == null ? 3 : 4)).commit();
        if (w.equals("play") || w.equals("skip") || (w.equals("toggle") && !on)) play(); else end();
        return START_NOT_STICKY;
    }
    private void play() {
        free(); int t = Store.p(this).getInt("track", 0);
        try {
            if (((AudioManager) getSystemService(AUDIO_SERVICE)).requestAudioFocus(this, AudioManager.STREAM_MUSIC, AudioManager.AUDIOFOCUS_GAIN) != AudioManager.AUDIOFOCUS_REQUEST_GRANTED) { end(); return; }
            if (t == 3) { p = new MediaPlayer(); p.setAudioStreamType(AudioManager.STREAM_MUSIC); p.setDataSource(this, Uri.parse(Store.p(this).getString("own", ""))); p.prepare(); }
            else p = MediaPlayer.create(this, t == 0 ? R.raw.m1 : t == 1 ? R.raw.m2 : R.raw.m3);
            p.setWakeMode(this, PowerManager.PARTIAL_WAKE_LOCK); p.setLooping(true); p.start(); on = true; startForeground(5, note()); redraw();
        } catch (Exception e) { android.util.Log.w("midnight", e); if (t == 3) Store.p(this).edit().putInt("track", 0).commit(); end(); }
    }
    private void end() { on = false; free(); ((AudioManager) getSystemService(AUDIO_SERVICE)).abandonAudioFocus(this); redraw(); stopForeground(true); stopSelf(); }
    private void free() { if (p != null) { try { p.stop(); } catch (IllegalStateException e) { } p.release(); p = null; } }
    private void redraw() { final Context c = getApplicationContext(); new Thread() { @Override public void run() { try { Draw.all(c); } catch (Exception e) { android.util.Log.w("midnight", e); } } }.start(); }
    @Override public void onAudioFocusChange(int g) {   // a call or another player
        if (p == null) return;
        if (g == AudioManager.AUDIOFOCUS_LOSS) end(); else if (g == AudioManager.AUDIOFOCUS_LOSS_TRANSIENT) p.pause(); else if (g == AudioManager.AUDIOFOCUS_LOSS_TRANSIENT_CAN_DUCK) p.setVolume(.25f, .25f); else if (g == AudioManager.AUDIOFOCUS_GAIN) { p.setVolume(1, 1); if (on && !p.isPlaying()) p.start(); }
    }
    @Override public void onDestroy() { if (on) { on = false; redraw(); } free(); super.onDestroy(); }
    private Notification note() {
        Notification.Builder b = null;
        if (Build.VERSION.SDK_INT >= 26) try {
            Class<?> k = Class.forName("android.app.NotificationChannel"); Object ch = k.getConstructor(String.class, CharSequence.class, int.class).newInstance("m", "الموسيقى", 2);
            NotificationManager.class.getMethod("createNotificationChannel", k).invoke(getSystemService(NOTIFICATION_SERVICE), ch); b = Notification.Builder.class.getConstructor(Context.class, String.class).newInstance(this, "m");
        } catch (Exception e) { android.util.Log.w("midnight", e); }
        if (b == null) b = new Notification.Builder(this);
        return b.setSmallIcon(R.drawable.note).setContentTitle(name(this)).setContentText("منتصف الليل").setOngoing(true).setShowWhen(false).setVisibility(Notification.VISIBILITY_PUBLIC).setContentIntent(PendingIntent.getActivity(this, 7, new Intent(this, Home.class), PendingIntent.FLAG_UPDATE_CURRENT | PendingIntent.FLAG_IMMUTABLE))
            .addAction(R.drawable.note, "إيقاف", pending(this, "stop")).addAction(R.drawable.note, "التالي", pending(this, "skip")).build();
    }
}
