package app.lastlantern.core;
import java.util.Arrays;
/** A path. Arcs become curves here, so that each surface only needs move, line, curve and close. */
public final class P {
    public byte[] op = new byte[32]; public float[] v = new float[128]; public int n, c; public boolean holes;
    private void put(int o, float... a) { if (n == op.length) op = Arrays.copyOf(op, n * 2); if (c + 6 > v.length) v = Arrays.copyOf(v, v.length * 2); op[n++] = (byte) o; for (float x : a) v[c++] = x; }
    public P move(float x, float y) { put(0, x, y); return this; }
    public P to(float x, float y) { put(1, x, y); return this; }
    public P curve(float a, float b, float d, float e, float x, float y) { put(2, a, b, d, e, x, y); return this; }
    public P close() { put(3); return this; }
    public P holes() { holes = true; return this; }
    public P rect(float x, float y, float w, float h) { return move(x, y).to(x + w, y).to(x + w, y + h).to(x, y + h).close(); }
    public P poly(float... a) { move(a[0], a[1]); for (int i = 2; i < a.length; i += 2) to(a[i], a[i + 1]); return close(); }
    public P arc(float x, float y, float r, double a0, double a1, boolean join) { return oval(x, y, r, r, a0, a1, join); }
    public P oval(float x, float y, float rx, float ry, double a0, double a1, boolean join) {
        int k = Math.max(1, (int) Math.ceil(Math.abs(a1 - a0) / (Math.PI / 2) - 1e-6)); double d = (a1 - a0) / k, t = 4 / 3. * Math.tan(d / 4);
        float sx = (float) (x + rx * Math.cos(a0)), sy = (float) (y + ry * Math.sin(a0)); if (join) to(sx, sy); else move(sx, sy);
        for (int i = 0; i < k; i++) { double p = a0 + i * d, q = p + d; curve((float) (x + rx * (Math.cos(p) - t * Math.sin(p))), (float) (y + ry * (Math.sin(p) + t * Math.cos(p))), (float) (x + rx * (Math.cos(q) + t * Math.sin(q))), (float) (y + ry * (Math.sin(q) - t * Math.cos(q))), (float) (x + rx * Math.cos(q)), (float) (y + ry * Math.sin(q))); }
        return this;
    }
    public P disc(float x, float y, float r) { return arc(x, y, r, 0, 2 * Math.PI, false).close(); }
    public P round(float x, float y, float w, float h, float r) {
        r = Math.min(r, Math.min(w, h) / 2); double q = Math.PI / 2;
        return move(x + r, y).to(x + w - r, y).arc(x + w - r, y + r, r, -q, 0, true).to(x + w, y + h - r).arc(x + w - r, y + h - r, r, 0, q, true).to(x + r, y + h).arc(x + r, y + h - r, r, q, 2 * q, true).to(x, y + r).arc(x + r, y + r, r, 2 * q, 3 * q, true).close();
    }
    /** A pointed window: x is its middle, y its foot. */
    public P lancet(float x, float y, float w, float h) { return arch(x, y, w, h, Math.min(w * .95f, h * .8f)); }
    public P arch(float x, float y, float w, float h, float rise) {
        float s = y - h + rise; return move(x - w / 2, y).to(x - w / 2, s).curve(x - w / 2, s - rise * .47f, x - w * .2f, s - rise * .82f, x, y - h).curve(x + w * .2f, s - rise * .82f, x + w / 2, s - rise * .47f, x + w / 2, s).to(x + w / 2, y).close();
    }
    /** One light of a rose window. a = 0 points up. */
    public P petal(float cx, float cy, double a, float r1, float r2, float wi, float wo) {
        float k = r2 - wo * .85f, C = (float) Math.cos(a), S = (float) Math.sin(a);
        float[] q = { -wi / 2, -r1, -wo / 2, -k, -wo / 2, -k - wo * .42f, -wo * .2f, -k - wo * .7f, 0, -r2, wo * .2f, -k - wo * .7f, wo / 2, -k - wo * .42f, wo / 2, -k, wi / 2, -r1, wi * .3f, -r1 + wi * .35f, -wi * .3f, -r1 + wi * .35f, -wi / 2, -r1 };
        for (int i = 0; i < q.length; i += 2) { float x = q[i], y = q[i + 1]; q[i] = cx + x * C - y * S; q[i + 1] = cy + x * S + y * C; }
        return move(q[0], q[1]).to(q[2], q[3]).curve(q[4], q[5], q[6], q[7], q[8], q[9]).curve(q[10], q[11], q[12], q[13], q[14], q[15]).to(q[16], q[17]).curve(q[18], q[19], q[20], q[21], q[22], q[23]).close();
    }
}
