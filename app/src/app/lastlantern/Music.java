package app.lastlantern;
import android.app.*; import android.content.*; import android.graphics.Bitmap; import android.media.*; import android.media.session.*; import android.net.Uri; import android.os.*; import app.lastlantern.core.*; import java.io.*; import java.util.Map;
/** The music and the weather sounds. They play on with the app closed; the widgets, the lock screen and headphones control them. */
public class Music extends Service implements AudioManager.OnAudioFocusChangeListener, MediaPlayer.OnCompletionListener, MediaPlayer.OnErrorListener {
    static volatile boolean on; private static volatile Music me; private static final int[] RAW = { R.raw.t0, R.raw.t1, R.raw.t2, R.raw.t3, R.raw.t4 }, LOOP = { R.raw.l_rain, R.raw.l_wind, R.raw.l_fire, R.raw.l_bells };
    private final Handler h = new Handler(Looper.getMainLooper()); private MediaPlayer p; private MediaSession s; private final AudioTrack[] loop = new AudioTrack[4]; private boolean hold, listening; private float duck = 1; private int loaded = -1, fails;
    private final AudioAttributes kind = new AudioAttributes.Builder().setUsage(AudioAttributes.USAGE_MEDIA).setContentType(AudioAttributes.CONTENT_TYPE_MUSIC).build();
    static Intent to(Context c, String what) { return new Intent(c, Music.class).setAction(what).setData(Uri.parse("lantern:music/" + what)); }
    static void send(Context c, String what) { try { if (Build.VERSION.SDK_INT >= 26) Context.class.getMethod("startForegroundService", Intent.class).invoke(c, to(c, what)); else c.startService(to(c, what)); } catch (Exception e) { App.note(c, e); } }
    static PendingIntent pending(Context c, String what) { if (Build.VERSION.SDK_INT >= 26) try { return (PendingIntent) PendingIntent.class.getMethod("getForegroundService", Context.class, int.class, Intent.class, int.class).invoke(null, c, 0, to(c, what), Show.FIX); } catch (Exception e) { App.note(c, e); } return PendingIntent.getService(c, 0, to(c, what), Show.FIX); }
    /** How far the piece has come, 0 to 1. */
    static float part() { Music m = me; try { MediaPlayer q = m == null ? null : m.p; int d = q == null ? 0 : q.getDuration(); return d > 0 ? Math.min(1, q.getCurrentPosition() / (float) d) : 0; } catch (IllegalStateException e) { return 0; } }
    static void levels() { final Music m = me; if (m != null) m.h.post(new Runnable() { @Override public void run() { m.mix(); } }); }
    @Override public IBinder onBind(Intent i) { return null; }
    private final BroadcastReceiver ear = new BroadcastReceiver() { @Override public void onReceive(Context c, Intent i) { if (AudioManager.ACTION_AUDIO_BECOMING_NOISY.equals(i.getAction())) pause(); else redraw(false); } };
    @Override public void onCreate() {
        super.onCreate(); me = this; s = new MediaSession(this, "lantern"); s.setFlags(MediaSession.FLAG_HANDLES_MEDIA_BUTTONS | MediaSession.FLAG_HANDLES_TRANSPORT_CONTROLS); s.setSessionActivity(Show.open(this, 0));
        s.setCallback(new MediaSession.Callback() { @Override public void onPlay() { play(); } @Override public void onPause() { pause(); } @Override public void onStop() { pause(); } @Override public void onSkipToNext() { step(1); } @Override public void onSkipToPrevious() { step(-1); } @Override public void onSeekTo(long t) { try { if (p != null) p.seekTo((int) t); } catch (IllegalStateException e) { } state(); redraw(false); } }, h); s.setActive(true);
    }
    @Override public int onStartCommand(Intent i, int f, int n) {
        String w = i == null || i.getAction() == null ? "" : i.getAction(); h.removeCallbacks(quit); try { startForeground(5, note()); } catch (RuntimeException e) { App.note(this, e); stopSelf(); return START_NOT_STICKY; }   // the system wants the notice first, each time
        if (w.equals("toggle")) { if (on) pause(); else play(); } else if (w.equals("next")) step(1); else if (w.equals("prev")) step(-1); else if (w.startsWith("track:")) { int t = Integer.parseInt(w.substring(6)); if (on && t == Store.track(this)) pause(); else { pick(t); play(); } } else if (w.equals("play")) play(); else pause();
        return START_NOT_STICKY;
    }
    private void pick(int t) { Store.p(this).edit().putInt("track", t).commit(); }
    private void step(int d) { int n = Store.p(this).contains("own") ? 6 : 5; pick((Store.track(this) + d + n) % n); play(); }
    private void play() {
        AudioManager a = (AudioManager) getSystemService(AUDIO_SERVICE); if (a.requestAudioFocus(this, AudioManager.STREAM_MUSIC, AudioManager.AUDIOFOCUS_GAIN) != AudioManager.AUDIOFOCUS_REQUEST_GRANTED) { pause(); return; }
        int t = Store.track(this); hold = false; duck = 1;
        try {
            if (p == null || loaded != t) {
                free(); p = new MediaPlayer(); p.setAudioAttributes(kind); p.setWakeMode(this, PowerManager.PARTIAL_WAKE_LOCK); if (t == 5) p.setDataSource(this, Uri.parse(Store.p(this).getString("own", ""))); else { android.content.res.AssetFileDescriptor d = getResources().openRawResourceFd(RAW[t]); p.setDataSource(d.getFileDescriptor(), d.getStartOffset(), d.getLength()); d.close(); }
                p.setOnCompletionListener(this); p.setOnErrorListener(this); p.prepare(); loaded = t;
            }
            p.setVolume(1, 1); p.start(); on = true; fails = 0; if (!listening) { IntentFilter q = new IntentFilter(AudioManager.ACTION_AUDIO_BECOMING_NOISY); q.addAction(Intent.ACTION_SCREEN_ON); registerReceiver(ear, q); listening = true; }
            mix(); state(); startForeground(5, note()); redraw(true); h.removeCallbacks(beat); h.postDelayed(beat, 8000);
        } catch (Exception e) { App.note(this, e); free(); if (t == 5 && fails++ == 0) { Store.p(this).edit().remove("own").putInt("track", 0).commit(); play(); } else pause(); }
    }
    private void pause() { pause(false); }
    /** wait: another sound asked for a moment only, so the music keeps its place. */
    private void pause(boolean wait) {
        boolean was = on; on = false; hold = wait; try { if (p != null && p.isPlaying()) p.pause(); } catch (IllegalStateException e) { free(); } mix(); if (!wait) ((AudioManager) getSystemService(AUDIO_SERVICE)).abandonAudioFocus(this); h.removeCallbacks(beat); state(); if (!wait) stopForeground(false); ((NotificationManager) getSystemService(NOTIFICATION_SERVICE)).notify(5, note()); redraw(was); h.removeCallbacks(quit); h.postDelayed(quit, 4 * 60000);
    }
    private final Runnable quit = new Runnable() { @Override public void run() { if (!on) { stopForeground(true); stopSelf(); } } };
    /** Moves the ravens on while the screen is lit. */
    private final Runnable beat = new Runnable() { @Override public void run() { if (!on) return; if (((PowerManager) getSystemService(POWER_SERVICE)).isInteractive()) redraw(false); h.postDelayed(this, 8000); } };
    private void free() { loaded = -1; if (p != null) { try { p.reset(); } catch (IllegalStateException e) { } p.release(); p = null; } }
    /** Starts, stops and sets the four weather sounds. Each one is a loop with no seam. */
    private void mix() {
        for (int i = 0; i < 4; i++) {
            int l = on ? Store.p(this).getInt("l" + i, i == 0 ? 2 : 0) : 0;
            try {
                if (l == 0) { if (loop[i] != null) { if (loop[i].getPlayState() == AudioTrack.PLAYSTATE_PLAYING) loop[i].pause(); if (!on || me == null) { loop[i].release(); loop[i] = null; } } continue; }
                if (loop[i] == null) {
                    InputStream in = getResources().openRawResource(LOOP[i]); ByteArrayOutputStream o = new ByteArrayOutputStream(); byte[] b = new byte[32768]; int n; while ((n = in.read(b)) > 0) o.write(b, 0, n); in.close(); byte[] w = o.toByteArray(); int len = (w.length - 44) & ~1;
                    AudioTrack q = new AudioTrack(kind, new AudioFormat.Builder().setSampleRate(22050).setEncoding(AudioFormat.ENCODING_PCM_16BIT).setChannelMask(AudioFormat.CHANNEL_OUT_MONO).build(), len, AudioTrack.MODE_STATIC, AudioManager.AUDIO_SESSION_ID_GENERATE); q.write(w, 44, len); q.setLoopPoints(0, len / 2, -1); loop[i] = q;
                }
                loop[i].setVolume(l / 5f * .75f * duck); if (loop[i].getPlayState() != AudioTrack.PLAYSTATE_PLAYING) loop[i].play();
            } catch (Exception e) { App.note(this, e); if (loop[i] != null) loop[i].release(); loop[i] = null; }
        }
    }
    /** play: the state of play has changed, so the curtain moves. */
    private void redraw(final boolean play) {
        final Context c = getApplicationContext(); final boolean now = on;
        new Thread() { @Override public void run() { try {
            Map<Integer, String> l = Show.list(c); if (play) { boolean stage = false; for (Map.Entry<Integer, String> e : l.entrySet()) if (e.getValue().equals("stage")) stage = true; else if (Art.music(e.getValue()) || Store.p(c).getInt("move", 0) == 1) Show.one(c, e.getKey(), e.getValue());
                if (stage) { M m = Store.model(c, 0); long t0 = SystemClock.uptimeMillis(); while (on == now) { float f = (SystemClock.uptimeMillis() - t0) / 1000f; if (f >= 1) break; for (Map.Entry<Integer, String> e : l.entrySet()) if (e.getValue().equals("stage")) { M q = Store.model(c, e.getKey()); q.open = now ? f : 1 - f; Show.put(c, e.getKey(), "stage", q, .55f); } Thread.sleep(35); } for (Map.Entry<Integer, String> e : l.entrySet()) if (e.getValue().equals("stage")) Show.one(c, e.getKey(), "stage"); } }
            else for (Map.Entry<Integer, String> e : l.entrySet()) if (e.getValue().equals("ravens")) Show.one(c, e.getKey(), "ravens");
        } catch (Exception e) { App.note(c, e); } } }.start();
    }
    @Override public void onCompletion(MediaPlayer q) { if (Store.p(this).getBoolean("again", false)) { try { q.seekTo(0); q.start(); state(); return; } catch (IllegalStateException e) { free(); } } step(1); }
    @Override public boolean onError(MediaPlayer q, int a, int b) { free(); pause(); return true; }
    @Override public void onAudioFocusChange(int g) {   // a call, or another player
        if (g == AudioManager.AUDIOFOCUS_LOSS) pause(); else if (g == AudioManager.AUDIOFOCUS_LOSS_TRANSIENT) { if (on) pause(true); } else if (g == AudioManager.AUDIOFOCUS_LOSS_TRANSIENT_CAN_DUCK) { duck = .25f; vol(); } else if (g == AudioManager.AUDIOFOCUS_GAIN) { duck = 1; vol(); if (hold) play(); }
    }
    private void vol() { try { if (p != null) p.setVolume(duck, duck); } catch (IllegalStateException e) { } mix(); }
    @Override public void onDestroy() { boolean was = on; on = false; h.removeCallbacksAndMessages(null); if (listening) unregisterReceiver(ear); free(); mix(); me = null; for (int i = 0; i < 4; i++) if (loop[i] != null) { loop[i].release(); loop[i] = null; } ((AudioManager) getSystemService(AUDIO_SERVICE)).abandonAudioFocus(this); s.setActive(false); s.release(); if (was) redraw(true); super.onDestroy(); }
    private Bitmap art; private int artOf = -1;
    private void state() {
        int t = Store.track(this); long at = 0, d = 0; try { if (p != null && loaded == t) { at = p.getCurrentPosition(); d = p.getDuration(); } } catch (IllegalStateException e) { }
        s.setPlaybackState(new PlaybackState.Builder().setActions(PlaybackState.ACTION_PLAY | PlaybackState.ACTION_PAUSE | PlaybackState.ACTION_PLAY_PAUSE | PlaybackState.ACTION_SKIP_TO_NEXT | PlaybackState.ACTION_SKIP_TO_PREVIOUS | PlaybackState.ACTION_SEEK_TO).setState(on ? PlaybackState.STATE_PLAYING : PlaybackState.STATE_PAUSED, at, on ? 1 : 0).build());
        if (art == null || artOf != t) try { M m = new M(); m.playing = true; m.open = 1; m.track = t; m.title = Store.title(this, t); art = Pen.paint(this, "stage", m, 512, 512, 380, 380, 0); artOf = t; } catch (RuntimeException e) { App.note(this, e); }
        s.setMetadata(new MediaMetadata.Builder().putString(MediaMetadata.METADATA_KEY_TITLE, Store.title(this, t)).putString(MediaMetadata.METADATA_KEY_ARTIST, "آخر قنديل").putLong(MediaMetadata.METADATA_KEY_DURATION, d).putBitmap(MediaMetadata.METADATA_KEY_ALBUM_ART, art).build());
    }
    private Notification note() {
        Notification.Builder b = null;
        if (Build.VERSION.SDK_INT >= 26) try { Class<?> k = Class.forName("android.app.NotificationChannel"); Object ch = k.getConstructor(String.class, CharSequence.class, int.class).newInstance("music", "الموسيقى", 2); NotificationManager.class.getMethod("createNotificationChannel", k).invoke(getSystemService(NOTIFICATION_SERVICE), ch); b = Notification.Builder.class.getConstructor(Context.class, String.class).newInstance(this, "music"); } catch (Exception e) { App.note(this, e); }
        if (b == null) b = new Notification.Builder(this);
        return b.setSmallIcon(R.drawable.note).setContentTitle(Store.title(this, Store.track(this))).setContentText("آخر قنديل").setLargeIcon(art).setOngoing(on).setShowWhen(false).setCategory(Notification.CATEGORY_TRANSPORT).setVisibility(Notification.VISIBILITY_PUBLIC).setContentIntent(Show.open(this, 0))
            .addAction(R.drawable.i_prev, "السابق", pending(this, "prev")).addAction(on ? R.drawable.i_pause : R.drawable.i_play, on ? "إيقاف" : "تشغيل", pending(this, "toggle")).addAction(R.drawable.i_next, "التالي", pending(this, "next")).setStyle(new Notification.MediaStyle().setMediaSession(s.getSessionToken()).setShowActionsInCompactView(0, 1, 2)).build();
    }
}
