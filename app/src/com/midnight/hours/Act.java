package com.midnight.hours;
import android.appwidget.AppWidgetManager; import android.content.*; import android.media.*; import android.widget.RemoteViews; import java.util.*;
/** What a tap does: a strike with its sound, the next design, fresh weather. */
public class Act extends BroadcastReceiver {
    private static volatile boolean busy;
    static String sound(String k) { return k.equals("clock") || k.equals("card1") ? "s_bell" : k.equals("bottles") || k.equals("card2") ? "s_glass" : k.equals("card3") ? "s_arrow" : k.equals("candles") ? "s_flame" : k.equals("gazette") ? "s_raven" : k.equals("rose") ? "s_chime" : "s_thunder"; }
    @Override public void onReceive(final Context c, final Intent in) {
        final String what = String.valueOf(in.getAction()); final int id = in.getIntExtra("id", 0); final PendingResult done = goAsync();
        new Thread() { @Override public void run() {
            try {
                AppWidgetManager m = AppWidgetManager.getInstance(c);
                if (what.equals("hit")) hit(c, m, id);
                else if (what.equals("next")) {
                    Draw.Look now = Draw.look(c, id); List<String> same = new ArrayList<String>(); for (Draw.Look k : Draw.looks(c).values()) if (k.kind == now.kind) same.add(k.key);
                    Store.p(c).edit().putString("d" + id, same.get((same.indexOf(now.key) + 1) % same.size())).commit(); Draw.show(c, m, id);
                } else { if (what.equals("fresh")) Store.load(c); else Job.midnight(c); Draw.all(c); }
            } catch (Exception e) { android.util.Log.w("midnight", e); } finally { done.finish(); }
        } }.start();
    }
    private void hit(Context c, AppWidgetManager m, int id) throws InterruptedException {
        if (busy) return; busy = true; MediaPlayer p = null; String k = Draw.look(c, id).key;
        try {
            if (Store.p(c).getBoolean("sfx", true)) { p = MediaPlayer.create(c, Draw.res(c, "raw", sound(k))); if (p != null) p.start(); }
            int lay = Draw.res(c, "layout", "w_" + k);
            for (int i = 1; i <= 9; i++) { RemoteViews v = new RemoteViews(c.getPackageName(), lay); v.setDisplayedChild(R.id.fx, i % 9); m.partiallyUpdateAppWidget(id, v); Thread.sleep(95); }
            for (int i = 0; p != null && i < 28 && p.isPlaying(); i++) Thread.sleep(100);
        } finally { busy = false; if (p != null) p.release(); }
    }
}
