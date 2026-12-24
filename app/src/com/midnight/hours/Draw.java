package com.midnight.hours;
import android.app.PendingIntent; import android.appwidget.*; import android.content.*; import android.graphics.*; import android.net.Uri; import android.os.*; import android.util.*; import android.widget.RemoteViews; import java.io.*; import java.text.SimpleDateFormat; import java.util.*;
/** Puts a design together. The places of words, clock and buttons come from assets/spec.txt, in the units of the painting. */
final class Draw {
    static final class Look { String key, name; int w, h, kind; int[] dial; float[] time; int ink; List<String[]> words = new ArrayList<String[]>(); float[][] at = new float[4][]; float r; int bInk, bBack; }
    private static LinkedHashMap<String, Look> looks; private static Typeface font;
    static synchronized LinkedHashMap<String, Look> looks(Context c) {
        if (looks != null) return looks;
        LinkedHashMap<String, Look> m = new LinkedHashMap<String, Look>(); Look k = null;
        try {
            BufferedReader in = new BufferedReader(new InputStreamReader(c.getAssets().open("spec.txt"), "UTF-8")); String l;
            while ((l = in.readLine()) != null) {
                String[] a = l.trim().split("\\s+");
                if (a[0].equals("D")) { k = new Look(); k.key = a[1]; k.w = Integer.parseInt(a[2]); k.h = Integer.parseInt(a[3]); k.kind = Integer.parseInt(a[4]); k.name = l.trim().split("\\s+", 6)[5]; m.put(k.key, k); }
                else if (a[0].equals("A")) k.dial = new int[] { Integer.parseInt(a[1]), Integer.parseInt(a[2]), Integer.parseInt(a[3]) };
                else if (a[0].equals("T")) { k.time = new float[] { Float.parseFloat(a[1]), Float.parseFloat(a[2]), Float.parseFloat(a[3]) }; k.ink = Color.parseColor(a[4]); }
                else if (a[0].equals("t")) k.words.add(a);
                else if (a[0].equals("b")) {
                    String[] q = a[1].split(","); for (int i = 0; i < 4; i++) { String[] v = q[i].split(":"); k.at[i] = new float[] { Float.parseFloat(v[0]), Float.parseFloat(v.length > 1 ? v[1] : a[2]) }; }
                    k.r = Float.parseFloat(a[3]); k.bInk = Color.parseColor(a[4]); k.bBack = Color.parseColor(a[5]);
                }
            }
            in.close(); font = Typeface.createFromAsset(c.getAssets(), "ruqaa.ttf"); looks = m;
        } catch (IOException e) { throw new RuntimeException(e); }
        return m;
    }
    static Look look(Context c, int id) { Look k = looks(c).get(Store.p(c).getString("d" + id, "clock")); return k == null ? looks(c).get("clock") : k; }
    static int res(Context c, String type, String name) { return c.getResources().getIdentifier(name, type, c.getPackageName()); }

    static void all(Context c) {
        AppWidgetManager m = AppWidgetManager.getInstance(c);
        for (String k : looks(c).keySet()) for (int id : m.getAppWidgetIds(new ComponentName(c.getPackageName(), c.getPackageName() + ".W_" + k))) show(c, m, id);
    }
    static String text(Context c, String key) {
        Locale ar = Locale.forLanguageTag("ar-u-nu-latn"); Date now = new Date(); String day = new SimpleDateFormat("EEEE", ar).format(now), date = new SimpleDateFormat("d MMMM", ar).format(now), t = Store.deg(c, "temp", true), w = Store.word(c), city = Store.p(c).getString("city", "");
        if (key.equals("day")) return day; if (key.equals("date")) return date; if (key.equals("dayc")) return day + "  " + date; if (key.equals("temp")) return t; if (key.equals("cond") || key.equals("wx2")) return w;
        if (key.equals("city")) return city; if (key.equals("wx")) return w + "   " + t; if (key.equals("wxc")) return city + "   " + w + "   " + t; if (key.equals("hilo")) return "\u2066" + Store.deg(c, "hi", false) + " / " + Store.deg(c, "lo", false) + "\u2069"; return "";
    }
    static Bitmap words(Context c, Look k, float s) {
        Bitmap b = Bitmap.createBitmap(Math.max(1, Math.round(k.w * s)), Math.max(1, Math.round(k.h * s)), Bitmap.Config.ARGB_8888); Canvas v = new Canvas(b); v.scale(s, s);
        Paint p = new Paint(Paint.ANTI_ALIAS_FLAG); p.setTypeface(font); p.setTextAlign(Paint.Align.CENTER);
        for (String[] a : k.words) {
            String t = text(c, a[1]); float x = Float.parseFloat(a[2]), y = Float.parseFloat(a[3]), z = Float.parseFloat(a[4]), most = Float.parseFloat(a[5]); p.setTextSize(z); float w = p.measureText(t); if (w > most) p.setTextSize(z * most / w);
            p.setColor(Color.parseColor(a[6])); if (a[7].equals("1")) p.setShadowLayer(7, 1, 3, 0xE6000000); else p.clearShadowLayer(); v.drawText(t, x, y, p);
        }
        p.clearShadowLayer(); p.setStrokeCap(Paint.Cap.ROUND); p.setStrokeJoin(Paint.Join.ROUND);
        for (int i = 0; i < 4; i++) {
            float x = k.at[i][0], y = k.at[i][1], r = k.r, q = r * .42f; p.setStyle(Paint.Style.FILL); p.setColor(k.bBack); v.drawCircle(x, y, r, p); p.setColor(k.bInk); p.setStyle(Paint.Style.STROKE); p.setStrokeWidth(r * .07f); v.drawCircle(x, y, r, p);
            Path g = new Path(); p.setStyle(Paint.Style.FILL);
            if (i == 0) { if (Music.on) { v.drawRect(x - q * .8f, y - q, x - q * .22f, y + q, p); v.drawRect(x + q * .22f, y - q, x + q * .8f, y + q, p); } else { g.moveTo(x - q * .6f, y - q); g.lineTo(x + q, y); g.lineTo(x - q * .6f, y + q); g.close(); v.drawPath(g, p); } }
            else if (i == 1) for (int j = 0; j < 2; j++) { g.reset(); g.moveTo(x - q + j * q, y - q * .9f); g.lineTo(x + j * q, y); g.lineTo(x - q + j * q, y + q * .9f); g.close(); v.drawPath(g, p); }
            else { p.setStyle(Paint.Style.STROKE); p.setStrokeWidth(r * .13f);
                if (i == 2) { v.drawArc(new RectF(x - q, y - q, x + q, y + q), -40, 290, false, p); p.setStyle(Paint.Style.FILL); double e = Math.toRadians(-40); float ex = x + q * (float) Math.cos(e), ey = y + q * (float) Math.sin(e); g.moveTo(ex + q * .45f, ey - q * .5f); g.lineTo(ex + q * .4f, ey + q * .5f); g.lineTo(ex - q * .6f, ey + q * .1f); g.close(); v.drawPath(g, p); }
                else for (int j = -1; j < 2; j++) v.drawLine(x - q, y + j * q * .7f, x + q, y + j * q * .7f, p); }
        }
        return b;
    }
    static PendingIntent tap(Context c, int id, String what) { return PendingIntent.getBroadcast(c, id * 8 + what.length(), new Intent(c, Act.class).setAction(what).setData(Uri.parse("w://" + id + "/" + what)).putExtra("id", id), PendingIntent.FLAG_UPDATE_CURRENT | PendingIntent.FLAG_IMMUTABLE); }
    static void show(Context c, AppWidgetManager m, int id) {
        Look k = look(c, id); DisplayMetrics dm = c.getResources().getDisplayMetrics(); Bundle o = m.getAppWidgetOptions(id); boolean flat = c.getResources().getConfiguration().orientation == 2;
        float W = o.getInt(flat ? AppWidgetManager.OPTION_APPWIDGET_MAX_WIDTH : AppWidgetManager.OPTION_APPWIDGET_MIN_WIDTH) * dm.density, H = o.getInt(flat ? AppWidgetManager.OPTION_APPWIDGET_MIN_HEIGHT : AppWidgetManager.OPTION_APPWIDGET_MAX_HEIGHT) * dm.density;
        if (W < 60 || H < 30) { W = 340 * dm.density; H = W * k.h / k.w; }
        // Keep the painting's shape: at most 10% of stretch, the rest stays clear around it.
        float want = (float) k.w / k.h, is = W / H, px = 0, py = 0; if (is > want * 1.1f) px = (W - H * want * 1.1f) / 2; else if (is < want / 1.1f) py = (H - W / want * 1.1f) / 2;
        float iw = W - 2 * px, ih = H - 2 * py, sx = iw / k.w, sy = ih / k.h;
        RemoteViews v = new RemoteViews(c.getPackageName(), res(c, "layout", "w_" + k.key)); v.setViewPadding(R.id.root, (int) px, (int) py, (int) px, (int) py);
        v.setImageViewBitmap(R.id.words, words(c, k, Math.min(1f, Math.max(.45f, Math.max(sx, sy)))));
        if (k.dial != null) pad(v, R.id.dialbox, k.dial[0] * sx, k.dial[1] * sy, (k.dial[0] + k.dial[2]) * sx, (k.dial[1] + k.dial[2]) * sy, iw, ih);
        if (k.time != null) { float x = k.time[0] * sx, y = k.time[1] * sy, a = Math.min(x, iw - x), b = Math.min(y, ih - y); pad(v, R.id.timebox, x - a, y - b, x + a, y + b, iw, ih); v.setTextViewTextSize(R.id.time, TypedValue.COMPLEX_UNIT_PX, k.time[2] * Math.min(sx, sy)); v.setTextColor(R.id.time, k.ink); }
        if (!Store.p(c).getBoolean("move", true)) v.setInt(R.id.amb, "setFlipInterval", 86400000);
        v.setDisplayedChild(R.id.fx, 0); v.setOnClickPendingIntent(R.id.b0, tap(c, id, "hit"));
        int[] z = { R.id.z1, R.id.z2, R.id.z3, R.id.z4 }, t = { R.id.b1, R.id.b2, R.id.b3, R.id.b4 };
        for (int i = 0; i < 4; i++) { float e = k.r * 1.3f; pad(v, z[i], (k.at[i][0] - e) * sx, (k.at[i][1] - e) * sy, (k.at[i][0] + e) * sx, (k.at[i][1] + e) * sy, iw, ih); }
        v.setOnClickPendingIntent(t[0], Music.pending(c, "toggle")); v.setOnClickPendingIntent(t[1], tap(c, id, "next")); v.setOnClickPendingIntent(t[2], tap(c, id, "fresh"));
        v.setOnClickPendingIntent(t[3], PendingIntent.getActivity(c, 7, new Intent(c, Home.class).addFlags(Intent.FLAG_ACTIVITY_NEW_TASK), PendingIntent.FLAG_UPDATE_CURRENT | PendingIntent.FLAG_IMMUTABLE));
        m.updateAppWidget(id, v);
    }
    static void pad(RemoteViews v, int id, float l, float t, float r, float b, float w, float h) { v.setViewPadding(id, Math.max(0, Math.round(l)), Math.max(0, Math.round(t)), Math.max(0, Math.round(w - r)), Math.max(0, Math.round(h - b))); }
}
