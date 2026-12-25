package app.lastlantern;
import android.content.*; import android.media.*; import app.lastlantern.core.*; import java.util.Map;
/** What the clock, the system and a tap on a widget set off. */
public class Act extends BroadcastReceiver {
    private static volatile boolean busy;
    @Override public void onReceive(final Context c, final Intent in) {
        final String a = String.valueOf(in.getAction()); final int id = in.getIntExtra("id", 0); final PendingResult r = goAsync();
        new Thread() { @Override public void run() { try { go(c.getApplicationContext(), a, id); } catch (Exception e) { App.note(c, e); } finally { r.finish(); } } }.start();
    }
    private static void go(Context c, String a, int id) throws InterruptedException {
        if (a.equals("hit")) { String k = Show.list(c).get(id); if (k != null) hit(c, id, k); return; }
        if (a.startsWith("level:")) { int i = Integer.parseInt(a.substring(6)); SharedPreferences s = Store.p(c); s.edit().putInt("l" + i, (s.getInt("l" + i, i == 0 ? 2 : 0) + 1) % 6).commit(); Music.levels(); Show.music(c); return; }
        if (a.equals("fresh")) { if (!Store.placed(c)) return; Store.load(c); Show.all(c); Clock.set(c); return; }
        Clock.set(c);   // a tick, a new start of the phone, a change of the clock or an update of the app
        for (Map.Entry<Integer, String> e : Show.list(c).entrySet()) if (!a.equals("tick") || !Art.music(e.getValue())) Show.one(c, e.getKey(), e.getValue());
        if (Store.placed(c) && Store.age(c) > 14 * 60000L) Clock.fetch(c);
    }
    static int sound(String k) { return k.equals("facade") ? R.raw.s_bell : k.equals("rose") ? R.raw.s_chime : k.equals("ravens") ? R.raw.s_raven : R.raw.s_flame; }
    private static void hit(Context c, int id, String k) throws InterruptedException {
        synchronized (Act.class) { if (busy) return; busy = true; } MediaPlayer p = null;
        try {
            if (Store.p(c).getBoolean("sfx", true)) { p = MediaPlayer.create(c, sound(k), new AudioAttributes.Builder().setUsage(AudioAttributes.USAGE_MEDIA).setContentType(AudioAttributes.CONTENT_TYPE_SONIFICATION).build(), ((AudioManager) c.getSystemService(Context.AUDIO_SERVICE)).generateAudioSessionId()); if (p != null) { p.setVolume(.7f, .7f); p.start(); } }
            long t0 = android.os.SystemClock.uptimeMillis(), long_ = 1100; M m = Store.model(c, id);
            while (true) { float f = (android.os.SystemClock.uptimeMillis() - t0) / (float) long_; if (f >= 1) break; m.fx = Math.max(.02f, f); Show.put(c, id, k, m, .55f); Thread.sleep(35); }
            Show.one(c, id, k); for (int i = 0; p != null && i < 25 && p.isPlaying(); i++) Thread.sleep(100);
        } finally { busy = false; if (p != null) p.release(); }
    }
}
