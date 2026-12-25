package app.lastlantern;
import android.app.PendingIntent; import android.appwidget.*; import android.content.*; import android.content.res.*; import android.graphics.Bitmap; import android.net.Uri; import android.os.*; import android.view.View; import android.widget.RemoteViews; import app.lastlantern.core.*; import java.util.*;
/** Puts the designs on the Home screen. */
final class Show {
    static final float UNIT = .3167f;   // dp to one unit of the drawings
    static final int[] FLAME = { R.id.f0, R.id.f1, R.id.f2, R.id.f3, R.id.f4, R.id.f5, R.id.f6 }, TAP = { R.id.z0, R.id.z1, R.id.z2, R.id.z3, R.id.z4, R.id.z5, R.id.z6, R.id.z7, R.id.z8, R.id.z9, R.id.z10, R.id.z11 }, HIT = { R.id.t0, R.id.t1, R.id.t2, R.id.t3, R.id.t4, R.id.t5, R.id.t6, R.id.t7, R.id.t8, R.id.t9, R.id.t10, R.id.t11 };
    static ComponentName name(Context c, String key) { return new ComponentName(c.getPackageName(), c.getPackageName() + ".W_" + key); }
    /** Each widget on the Home screen, with its design. */
    static LinkedHashMap<Integer, String> list(Context c) { LinkedHashMap<Integer, String> r = new LinkedHashMap<Integer, String>(); AppWidgetManager m = AppWidgetManager.getInstance(c); if (m == null) return r; for (String k : Art.KEYS) for (int id : m.getAppWidgetIds(name(c, k))) r.put(id, Store.design(c, id, k)); return r; }
    static void all(Context c) { for (Map.Entry<Integer, String> e : list(c).entrySet()) one(c, e.getKey(), e.getValue()); }
    static void music(Context c) { for (Map.Entry<Integer, String> e : list(c).entrySet()) if (Art.music(e.getValue())) one(c, e.getKey(), e.getValue()); }
    static void one(Context c, int id, String key) { put(c, id, key, Store.model(c, id), 1); }
    static float radius(Context c) { Resources r = c.getResources(); int i = Build.VERSION.SDK_INT >= 31 ? r.getIdentifier("system_app_widget_background_radius", "dimen", "android") : 0; return i != 0 ? r.getDimension(i) : 26 * r.getDisplayMetrics().density; }
    /** sharp: 1 for a still picture, less for the quick ones of an effect. */
    static synchronized void put(Context c, int id, String key, M m, float sharp) {
        try {
            AppWidgetManager w = AppWidgetManager.getInstance(c); Bundle o = w.getAppWidgetOptions(id); float d = c.getResources().getDisplayMetrics().density; boolean land = c.getResources().getConfiguration().orientation == Configuration.ORIENTATION_LANDSCAPE;
            int dw = o.getInt(land ? AppWidgetManager.OPTION_APPWIDGET_MAX_WIDTH : AppWidgetManager.OPTION_APPWIDGET_MIN_WIDTH), dh = o.getInt(land ? AppWidgetManager.OPTION_APPWIDGET_MIN_HEIGHT : AppWidgetManager.OPTION_APPWIDGET_MAX_HEIGHT);
            if (dw <= 0 || dh <= 0) { boolean strip = key.equals("belfry"), big = key.equals("facade") || key.equals("rose") || key.equals("wheel"); dw = key.equals("candles") ? 180 : 370; dh = strip ? 100 : big ? 400 : 210; }
            dw = Math.max(60, dw); dh = Math.max(60, dh); float vw = dw * d, vh = dh * d, k = Math.min(1, (float) Math.sqrt(2600000 / (vw * vh))) * sharp;   // at most about 10 MB a picture
            Bitmap b = Pen.paint(c, key, m, Math.round(vw * k), Math.round(vh * k), dw / UNIT, dh / UNIT, radius(c) * k);
            RemoteViews v = new RemoteViews(c.getPackageName(), R.layout.w); v.setImageViewBitmap(R.id.img, b); v.setContentDescription(R.id.img, Art.NAMES[Arrays.asList(Art.KEYS).indexOf(key)] + "، " + m.time + "، " + m.date() + (Art.music(key) ? "، " + m.title : "، " + m.sky())); v.setOnClickPendingIntent(R.id.img, open(c, id)); float q = UNIT * d; int f = 0; boolean bell = false, raven = false;
            for (M.Spot s : m.moves) { int at = s.what.equals("flame") ? f < 7 ? FLAME[f++] : 0 : s.what.equals("bell") ? R.id.bell : R.id.raven; if (at == 0) continue; bell |= at == R.id.bell; raven |= at == R.id.raven; v.setViewVisibility(at, View.VISIBLE); pad(v, at, s, q, vw, vh); }
            for (; f < 7; f++) v.setViewVisibility(FLAME[f], View.GONE); if (!bell) v.setViewVisibility(R.id.bell, View.GONE); if (!raven) v.setViewVisibility(R.id.raven, View.GONE);
            for (int i = 0; i < TAP.length; i++) { if (i >= m.taps.size()) { v.setViewVisibility(TAP[i], View.GONE); continue; } M.Spot s = m.taps.get(i); v.setViewVisibility(TAP[i], View.VISIBLE); pad(v, TAP[i], s, q, vw, vh); v.setContentDescription(HIT[i], s.say); v.setOnClickPendingIntent(HIT[i], act(c, id, s.what)); }
            w.updateAppWidget(id, v);
        } catch (RuntimeException e) { App.note(c, e); }
    }
    private static void pad(RemoteViews v, int at, M.Spot s, float q, float w, float h) { int l = Math.max(0, Math.round(s.x * q)), t = Math.max(0, Math.round(s.y * q)); v.setViewPadding(at, l, t, Math.max(0, Math.round(w - (s.x + s.w) * q)), Math.max(0, Math.round(h - (s.y + s.h) * q))); }
    static final int FIX = PendingIntent.FLAG_UPDATE_CURRENT | PendingIntent.FLAG_IMMUTABLE;
    static PendingIntent open(Context c, int id) { return PendingIntent.getActivity(c, 0, new Intent(c, Home.class).setAction(Intent.ACTION_MAIN).addCategory(Intent.CATEGORY_LAUNCHER).addFlags(Intent.FLAG_ACTIVITY_NEW_TASK), FIX); }
    static PendingIntent act(Context c, int id, String what) {
        if (what.equals("toggle") || what.equals("next") || what.equals("prev") || what.startsWith("track:")) return Music.pending(c, what);
        return PendingIntent.getBroadcast(c, 0, new Intent(c, Act.class).setAction(what).putExtra("id", id).setData(Uri.parse("lantern:" + what + "/" + id)).addFlags(Intent.FLAG_RECEIVER_FOREGROUND), FIX);
    }
}
