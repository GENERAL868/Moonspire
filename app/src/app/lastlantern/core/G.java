package app.lastlantern.core;
/** What the designs draw on: the phone's canvas, or the test bench's. Lengths are in units, 1200 to four columns. */
public abstract class G {
    public float W, H;
    public abstract void save(); public abstract void restore(); public abstract void move(float x, float y); public abstract void turn(double a); public abstract void zoom(float x, float y); public abstract void clip(P p);
    public abstract void fill(P p, int color); public abstract void fill(P p, Wash w); public abstract void line(P p, int color, float width);
    public abstract void pic(String name, float x, float y, float w, float h, float alpha);
    /** Fills the box with the picture and cuts what is too much. up: 0 keeps its top, 1 its foot. */
    public abstract void cover(String name, float x, float y, float w, float h, float alpha, float up);
    public abstract void words(String s, String font, float size, float x, float y, int color, float shadow);
    public abstract float wide(String s, String font, float size);
    public static final class Wash { public boolean round; public float x0, y0, x1, y1; public int[] col; public float[] at; }
    public static Wash down(float y0, float y1, int... col) { return across(0, y0, 0, y1, col); }
    public static Wash across(float x0, float y0, float x1, float y1, int... col) { Wash w = new Wash(); w.x0 = x0; w.y0 = y0; w.x1 = x1; w.y1 = y1; w.col = col; w.at = new float[col.length]; for (int i = 0; i < col.length; i++) w.at[i] = i / (col.length - 1f); return w; }
    public static Wash light(float x, float y, float r, int col, float a) { Wash w = new Wash(); w.round = true; w.x0 = x; w.y0 = y; w.x1 = r; w.col = new int[] { al(col, a), al(col, a * .62f), al(col, a * .26f), al(col, a * .07f), al(col, 0) }; w.at = new float[] { 0, .22f, .48f, .75f, 1 }; return w; }
    /** The colour with this much of its strength. */
    public static int al(int c, float a) { return (Math.max(0, Math.min(255, Math.round((c >>> 24) * a))) << 24) | (c & 0xFFFFFF); }
    public static int mix(int a, int b, float t) { int o = 0; for (int s = 0; s < 32; s += 8) o |= Math.round(((a >>> s) & 255) * (1 - t) + ((b >>> s) & 255) * t) << s; return o; }
    public void rect(float x, float y, float w, float h, int c) { fill(new P().rect(x, y, w, h), c); }
    public void disc(float x, float y, float r, int c) { fill(new P().disc(x, y, r), c); }
    public void ring(float x, float y, float r, int c, float w) { line(new P().disc(x, y, r), c, w); }
    public void seg(float a, float b, float x, float y, int c, float w) { line(new P().move(a, b).to(x, y), c, w); }
    public void glow(float x, float y, float r, int c, float a) { if (a > 0 && r > 0) fill(new P().disc(x, y, r), light(x, y, r, c, Math.min(1, a))); }
}
