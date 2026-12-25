package app.lastlantern;
import android.content.Context; import android.content.res.Resources; import android.graphics.*; import app.lastlantern.core.*; import java.util.*;
/** The phone's drawing surface for the designs. */
final class Pen extends G {
    private static final HashMap<String, Bitmap> pics = new HashMap<String, Bitmap>(); private static final HashMap<String, Typeface> faces = new HashMap<String, Typeface>();
    private final Canvas c; private final Context x; private final Paint p = new Paint(Paint.ANTI_ALIAS_FLAG | Paint.FILTER_BITMAP_FLAG | Paint.DITHER_FLAG), t = new Paint(Paint.ANTI_ALIAS_FLAG | Paint.SUBPIXEL_TEXT_FLAG | Paint.LINEAR_TEXT_FLAG | Paint.FILTER_BITMAP_FLAG);
    private Pen(Context x, Canvas c, float w, float h) { this.x = x.getApplicationContext(); this.c = c; W = w; H = h; p.setStrokeCap(Paint.Cap.ROUND); p.setStrokeJoin(Paint.Join.ROUND); t.setTextLocale(new Locale("ar")); }
    static void forget() { synchronized (pics) { pics.clear(); } }
    /** Draws a design in a picture of wpx by hpx, with round corners. w and h are its size in units. */
    static Bitmap paint(Context x, String key, M m, int wpx, int hpx, float w, float h, float radius) {
        Bitmap b = Bitmap.createBitmap(Math.max(1, wpx), Math.max(1, hpx), Bitmap.Config.ARGB_8888); Canvas c = new Canvas(b); c.save(); c.scale(b.getWidth() / w, b.getHeight() / h); Art.draw(key, new Pen(x, c, w, h), m); c.restore();
        Path q = new Path(); q.setFillType(Path.FillType.INVERSE_WINDING); q.addRoundRect(new RectF(0, 0, b.getWidth(), b.getHeight()), radius, radius, Path.Direction.CW); Paint e = new Paint(Paint.ANTI_ALIAS_FLAG); e.setXfermode(new PorterDuffXfermode(PorterDuff.Mode.CLEAR)); c.drawPath(q, e); return b;
    }
    static Typeface face(Context x, String n) { synchronized (faces) { Typeface f = faces.get(n); if (f == null) { f = Typeface.createFromAsset(x.getAssets(), "f_" + n + ".ttf"); faces.put(n, f); } return f; } }
    private Bitmap pic(String n) {
        synchronized (pics) { Bitmap b = pics.get(n); if (b == null) { Resources r = x.getResources(); BitmapFactory.Options o = new BitmapFactory.Options(); o.inScaled = false; b = BitmapFactory.decodeResource(r, r.getIdentifier(n, "drawable", x.getPackageName()), o); if (b == null) throw new IllegalStateException("no picture " + n); pics.put(n, b); } return b; }
    }
    private static Path path(P p) {
        Path o = new Path(); if (p.holes) o.setFillType(Path.FillType.EVEN_ODD); float[] v = p.v; int k = 0;
        for (int i = 0; i < p.n; i++) switch (p.op[i]) { case 0: o.moveTo(v[k], v[k + 1]); k += 2; break; case 1: o.lineTo(v[k], v[k + 1]); k += 2; break; case 2: o.cubicTo(v[k], v[k + 1], v[k + 2], v[k + 3], v[k + 4], v[k + 5]); k += 6; break; default: o.close(); }
        return o;
    }
    private void plain(int color) { p.setShader(null); p.setStyle(Paint.Style.FILL); p.setColor(color); }
    @Override public void save() { c.save(); } @Override public void restore() { c.restore(); } @Override public void move(float a, float b) { c.translate(a, b); } @Override public void turn(double a) { c.rotate((float) Math.toDegrees(a)); } @Override public void zoom(float a, float b) { c.scale(a, b); } @Override public void clip(P q) { c.clipPath(path(q)); }
    @Override public void fill(P q, int color) { plain(color); c.drawPath(path(q), p); }
    @Override public void fill(P q, Wash w) { plain(0xFF000000); p.setShader(w.round ? new RadialGradient(w.x0, w.y0, w.x1, w.col, w.at, Shader.TileMode.CLAMP) : new LinearGradient(w.x0, w.y0, w.x1, w.y1, w.col, w.at, Shader.TileMode.CLAMP)); c.drawPath(path(q), p); p.setShader(null); }
    @Override public void line(P q, int color, float w) { plain(color); p.setStyle(Paint.Style.STROKE); p.setStrokeWidth(w); c.drawPath(path(q), p); }
    @Override public void pic(String n, float a, float b, float w, float h, float alpha) { plain(0xFF000000); p.setAlpha(Math.round(alpha * 255)); c.drawBitmap(pic(n), null, new RectF(a, b, a + w, b + h), p); }
    @Override public void cover(String n, float a, float b, float w, float h, float alpha, float up) { Bitmap i = pic(n); float k = Math.max(w / i.getWidth(), h / i.getHeight()), iw = i.getWidth() * k, ih = i.getHeight() * k; c.save(); c.clipRect(a, b, a + w, b + h); pic(n, a - (iw - w) / 2, b - (ih - h) * up, iw, ih, alpha); c.restore(); }
    @Override public void words(String s, String font, float size, float a, float b, int color, float shadow) { t.setTypeface(face(x, font)); t.setTextSize(size); t.setColor(color); if (shadow > 0) t.setShadowLayer(shadow, 0, shadow * .5f, 0xB0000000); else t.clearShadowLayer(); c.drawText(s, a, b, t); }
    @Override public float wide(String s, String font, float size) { t.setTypeface(face(x, font)); t.setTextSize(size); return t.measureText(s); }
}
