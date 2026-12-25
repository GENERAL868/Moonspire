package app.lastlantern.core;
/** The eight designs. Each one lays itself out for the room that it gets. */
public final class Art {
    public static final String[] KEYS = { "lamp", "facade", "rose", "belfry", "stage", "ravens", "wheel", "candles" };
    public static final String[] NAMES = { "آخر قنديل", "واجهة الكاتدرائية", "تقويم الوردية", "برج الأجراس", "مسرح المدينة", "غربان الأسلاك", "عجلة الليل", "ثريا البطارية" };
    public static final String[] SAYS = { "الوقت والطقس، وكلما كبّرته ظهرت الساعات ثم الأيام", "ساعة بعقارب في نافذة وردية، والأيام القادمة نوافذ", "أيام الشهر زجاج ملوّن، واليوم مضيء", "خمسة أجراس، لكل جرس مقطوعة", "الستارة تنفتح مع الموسيقى", "طيور الأسلاك تطير مع تقدم اللحن", "مقطوعة لكل وقت من الليل، وخلّاط مطر وريح ونار", "عدد الشموع المشتعلة هو شحن الجوال" };
    static final int IV = 0xFFF1E7D2, INK = 0xFF0B0D14, BR = 0xFFB98F4E, ST = 0xFF8C8474, DK = 0xFF0F0E0C;
    public static final int[][] MOODS = { { 0xFF0D131C, 0xFF34424F, 0xFFF2B65C }, { 0xFF16070C, 0xFF64202C, 0xFFF3A878 }, { 0xFF07120E, 0xFF285044, 0xFFD3DE84 }, { 0xFF110B1D, 0xFF4B3866, 0xFFE9B4C4 } };
    public static final String[] MOOD = { "ليل الضباب", "ليل قرمزي", "غاز أخضر", "بنفسج السَّحَر" };
    final G g; final M m; final float W, H; final int acc, top, bot;
    private Art(G g, M m) { this.g = g; this.m = m; W = g.W; H = g.H; int[] c = MOODS[Math.max(0, Math.min(3, m.mood))]; top = c[0]; bot = c[1]; acc = c[2]; }
    public static void draw(String key, G g, M m) {
        m.taps.clear(); m.moves.clear(); Art a = new Art(g, m);
        if (key.equals("facade")) a.facade(); else if (key.equals("rose")) a.rose(); else if (key.equals("belfry")) a.belfry(); else if (key.equals("stage")) a.stage(); else if (key.equals("ravens")) a.ravens(); else if (key.equals("wheel")) a.wheel(); else if (key.equals("candles")) a.candles(); else a.lamp();
    }
    public static boolean music(String key) { return key.equals("belfry") || key.equals("stage") || key.equals("ravens") || key.equals("wheel"); }
    static double sin(double a) { return Math.sin(a); } static double cos(double a) { return Math.cos(a); }
    static float lim(float a, float x, float b) { return Math.max(a, Math.min(b, x)); }
    float beat() { return m.fx < 0 ? 0 : (float) sin(Math.PI * m.fx); }

    // ---- words: Arabic from right to left, with figures in a face of their own
    private static boolean letter(char c) { return c >= 0x600 && c <= 0x6ff && !(c >= 0x660 && c <= 0x669); }
    private float word(String w, float size, float x, float y, int col, float sh, boolean go) {
        if (letter(w.charAt(0))) { if (go) g.words(w, m.ar, size, x, y, col, sh); return g.wide(w, m.ar, size); }
        if (!m.indic) { float z = size * .94f; if (go) g.words(w, m.num, z, x, y, col, sh); return g.wide(w, m.num, z); }
        float d = 0; int i = 0;
        while (i < w.length()) {
            boolean dig = w.charAt(i) >= '0' && w.charAt(i) <= '9'; int j = i; StringBuilder b = new StringBuilder();
            while (j < w.length() && (w.charAt(j) >= '0' && w.charAt(j) <= '9') == dig) { char c = w.charAt(j++); b.append(dig ? (char) (c - '0' + 0x660) : c); }
            String f = dig ? (m.ar.equals("ruqaa") ? "amiri" : m.ar) : m.num; float z = dig ? size * 1.12f : size * .9f; if (go) g.words(b.toString(), f, z, x + d, y, col, sh); d += g.wide(b.toString(), f, z); i = j;
        }
        return d;
    }
    /** al: 0 = x is the left edge, .5 the middle, 1 the right edge. fit: the most room, or 0. */
    float text(String t, float x, float y, float size, int col, float al, float fit, float sh) {
        if (t == null || t.length() == 0) return 0;
        String[] q = t.trim().split(" +"); java.util.ArrayList<String> r = new java.util.ArrayList<String>();   // runs of Arabic stay whole
        for (String s : q) { int k = r.size() - 1; if (k >= 0 && letter(s.charAt(0)) && letter(r.get(k).charAt(0))) r.set(k, r.get(k) + " " + s); else r.add(s); }
        float w = 0; for (int i = 0; i < r.size(); i++) w += word(r.get(i), size, 0, 0, 0, 0, false) + (i > 0 ? size * .26f : 0);
        if (fit > 0 && w > fit) { size *= fit / w; w = fit; }
        float p = x - w * al; boolean rtl = false; for (String s : r) rtl |= letter(s.charAt(0));
        for (int i = 0; i < r.size(); i++) p += word(r.get(rtl ? r.size() - 1 - i : i), size, p, y, col, sh, true) + size * .26f;
        return w;
    }
    float text(String t, float x, float y, float size, int col) { return text(t, x, y, size, col, .5f, 0, 0); }

    // ---- small parts
    void quat(float x, float y, float r, int c) { P p = new P(); for (int i = 0; i < 4; i++) p.disc(x + r * .46f * (float) cos(Math.PI / 4 + i * Math.PI / 2), y + r * .46f * (float) sin(Math.PI / 4 + i * Math.PI / 2), r * .46f); p.disc(x, y, r * .4f); g.fill(p, c); }
    void icon(String k, float x, float y, float q, int c) {
        P p = new P();
        if (k.equals("play")) p.poly(x - q * .55f, y - q, x + q * .95f, y, x - q * .55f, y + q);
        else if (k.equals("pause")) p.rect(x - q * .75f, y - q, q * .5f, q * 2).rect(x + q * .25f, y - q, q * .5f, q * 2);
        else if (k.equals("next")) p.poly(x - q, y - q * .8f, x + q * .4f, y, x - q, y + q * .8f).rect(x + q * .5f, y - q * .8f, q * .28f, q * 1.6f);
        else p.poly(x + q, y - q * .8f, x - q * .4f, y, x + q, y + q * .8f).rect(x - q * .78f, y - q * .8f, q * .28f, q * 1.6f);
        g.fill(p, c);
    }
    void toggle(float x, float y, float r, int c, int ink) { g.disc(x, y, r, c); icon(m.playing ? "pause" : "play", x, y, r * .4f, ink); float t = Math.max(r, 78); m.tap("toggle", m.playing ? "إيقاف" : "تشغيل", x - t, y - t, 2 * t, 2 * t); }
    void step(String k, float x, float y, float q, int c) { icon(k, x, y, q, c); float t = 66; m.tap(k, k.equals("next") ? "التالي" : "السابق", x - t, y - 76, 2 * t, 152); }
    void cloud(float x, float y, float k, int c) { g.fill(new P().disc(x - 22 * k, y + 4 * k, 17 * k), c); g.fill(new P().disc(x, y - 9 * k, 23 * k), c); g.fill(new P().disc(x + 24 * k, y + 3 * k, 18 * k), c); g.fill(new P().round(x - 39 * k, y + 2 * k, 81 * k, 19 * k, 9.5f * k), c); }
    void moonlet(float x, float y, float k, int c) { P p = new P().arc(x, y, 24 * k, -.5 * Math.PI - .35, .5 * Math.PI + .75, false); p.arc(x - 10 * k, y - 3 * k, 21 * k, .5 * Math.PI + .25, -.5 * Math.PI + .35, true).close(); g.fill(p, c); }
    void weather(int kind, float x, float y, float k, int c, int c2) {
        if (kind == Sky.MOON) moonlet(x, y, k, c2);
        if (kind == Sky.SUN) { g.disc(x, y, 15 * k, c2); for (int i = 0; i < 8; i++) { double a = i * Math.PI / 4; g.seg(x + 22 * k * (float) cos(a), y + 22 * k * (float) sin(a), x + 31 * k * (float) cos(a), y + 31 * k * (float) sin(a), c2, 4 * k); } }
        if (kind == Sky.PART) { g.disc(x + 16 * k, y - 14 * k, 16 * k, c2); cloud(x - 3 * k, y + 4 * k, .86f * k, c); }
        if (kind == Sky.CLOUD) cloud(x, y, k * .9f, c);
        if (kind == Sky.RAIN || kind == Sky.SNOW || kind == Sky.STORM) cloud(x, y - 8 * k, k * .9f, c);
        if (kind == Sky.RAIN) for (int d = -18; d < 30; d += 20) g.seg(x + d * k, y + 18 * k, x + (d - 5) * k, y + 32 * k, c, 4 * k);
        if (kind == Sky.SNOW) for (int d = -18; d < 30; d += 20) g.disc(x + d * k, y + (24 + (d == 2 ? 6 : 0)) * k, 4 * k, c);
        if (kind == Sky.STORM) g.fill(new P().poly(x + 6 * k, y + 14 * k, x - 9 * k, y + 32 * k, x + 1 * k, y + 32 * k, x - 4 * k, y + 46 * k, x + 13 * k, y + 27 * k, x + 4 * k, y + 27 * k, x + 12 * k, y + 14 * k), c2);
        if (kind == Sky.FOG) for (int i = 0; i < 4; i++) g.fill(new P().round(x - 32 * k + (i % 2) * 8 * k, y - 22 * k + i * 13 * k, 56 * k, 6 * k, 3 * k), c);
    }
    void sky(boolean day) { g.fill(new P().rect(0, 0, W, H), day ? G.down(0, H, 0xFFB9CAD1, 0xFFEFE4D0) : G.down(0, H, top, bot)); }
    void town(String n, float foot, float h, float a) { float w = Math.max(W, h * 5), low = Math.max(0, w / 5 - h); g.save(); g.clip(new P().rect(0, 0, W, foot)); g.pic(n, (W - w) / 2, foot - w / 5 + low, w, w / 5, a); g.restore(); }
    void stone(float x, float y, float w, float h, int a, int b) { g.fill(new P().rect(x, y, w, h), G.down(y, y + h, a, b)); g.cover("stone", x, y, w, h, .8f, 0); }
    /** A soft shade that lies inside an edge. */
    void inner(P p, float w) { for (int i = 4; i > 0; i--) g.line(p, 0x26000000, w * i / 2f); }
    float bar(String what, float h, int ground) {   // the foot of a music design: title at the right, controls at the left
        float y = H - h, r = Math.min(46, h * .33f), c = y + h / 2 + 2; g.rect(0, y, W, h + 2, ground); g.rect(0, y, W, 4, BR); boolean s = W < 760;
        float l = s ? 74 : 124; toggle(l, c, r, acc, INK); float used = l + r + 26; if (!s) { step("next", l + 112, c, r * .46f, IV); used = l + 160; } if (W > 1100) { step("prev", l + 224, c, r * .46f, IV); used = l + 272; }
        float z = s ? 54 : Math.min(84, h * .56f); text(m.title, W - (s ? 44 : 66), c + z * .27f, z, IV, 1, W - used - (s ? 60 : 90), 0); return y;
    }

    // ---- 1. the last lantern
    void lantern(float x, float y, float k) {   // x its middle, y its ring
        float b = beat(); boolean lit = true; int c = acc; float cy = y + 185 * k; 
        for (float q = y - 21 * k; q > -30; q -= 19 * k) { boolean wide = Math.round((y - q) / (19 * k)) % 2 == 0; g.line(new P().oval(x, q, 12 * k * (wide ? .95f : .55f), 12 * k, 0, 6.2832, false), 0xFF2F2A26, 4 * k); }
        boolean day = m.light; g.glow(x, cy, 430 * k * (1 + .35f * b), G.mix(0xFFF09A3C, c, .4f), (day ? .20f : .46f) + .4f * b); g.glow(x, cy, 200 * k * (1 + .3f * b), 0xFFFFC870, (day ? .35f : .7f) + .3f * b);
        g.pic("lantern", x - 100 * k, y - 10 * k, 200 * k, 340 * k, 1); float f = .975f * k * (1 + .35f * b), fy = y + 232 * k;
        if (m.moving && m.fx < 0) m.moves.add(new M.Spot("flame", "", x - 50 * f, fy - 104 * f, 100 * f, 120 * f)); else g.pic("flame0", x - 50 * f, fy - 104 * f, 100 * f, 120 * f, 1);
        if (b > 0) { g.glow(x, y + 190 * k, 130 * k, 0xFFFFF2C8, b); for (int i = 0; i < 14; i++) { double a = i * 2 * Math.PI / 14 + .2, r = (120 + 330 * m.fx) * k; g.disc(x + (float) (r * cos(a)), cy + (float) (r * sin(a)) - 60 * k * m.fx, (7 - 5 * m.fx) * k, G.al(0xFFFFC870, b)); } }
        m.tap("hit", "أشعل القنديل", x - 105 * k, Math.max(0, y - 10 * k), 210 * k, 345 * k);
    }
    void lamp() {
        boolean day = m.light; int ink = day ? 0xFF22303A : IV, ac = day ? 0xFF8A4E0E : acc, so = day ? 0xFF43535D : 0xFFCBD5DB; sky(day); if (!day) g.pic("fog", -W * .1f, H * .35f, W * 1.2f, H * .6f, .5f);
        if (H > 430) town("city_a", H + 8, Math.min(300, H * .42f), day ? .34f : .8f);
        float s, sh = day ? 0 : 8;
        if (W < 760) {
            if (H < 430) {
                if (W < 430) { s = Math.min(H / 390, W / 230); lantern(W / 2 - 14, 34 * s, s * .92f); if (m.ready) text(m.temp + "°", W - 26, H - 26, 62, ink, 1, 0, sh); return; }
                s = H / 350; lantern(W - 100 * s, 26 * s, .86f * s); float room = W - 230 * s; text(m.time, 26 + room / 2, H * .60f, 178, ink, .5f, room, 0); text(m.dayName + " " + m.day, 26 + room / 2, H * .60f + 74, 52, ac, .5f, room, 0); return;
            }
            float rows = Math.max(0, (H - 690) / 92); int n = Math.min((int) rows, m.next.size()); float h = H - n * 92 - (n > 0 ? 24 : 0); s = Math.min(1.25f, h / 640);
            lantern(W / 2, 40 * s, .92f * s); text(m.time, W / 2, h - 142, 186, ink, .5f, W - 70, sh); text(m.ready ? m.dayName + "  " + m.temp + "°" : m.date(), W / 2, h - 58, 62, ac, .5f, W - 80, sh);
            if (n > 0) { panel(26, h, W - 52, n * 92 + 4, day); for (int i = 0; i < n; i++) { M.Day d = m.next.get(i); float y = h + 46 + i * 92; text(d.name, W - 54, y + 17, 50, so, 1, 210, 0); weather(d.kind, W / 2 - 14, y, 1f, so, acc2(day)); text(d.hi + "°", 170, y + 19, 54, ink, .5f, 0, 0); text(d.lo + "°", 78, y + 17, 44, G.al(so, .75f), .5f, 0, 0); } }
            return;
        }
        if (H < 430) { s = H / 350; lantern(130 * s, 24 * s, .88f * s); float r = 330; text(m.time, (250 * s + W - r - 40) / 2, H * .5f + 76, 214, ink, .5f, W - r - 60 - 250 * s, 0); text(m.date(), W - 40, H * .5f - 14, 64, ac, 1, r, 0); text(m.sky(), W - 40, H * .5f + 78, 58, so, 1, r, 0); return; }
        boolean hr = H >= 800 && m.hours.size() > 0, dy = H >= 1060 && m.next.size() > 0; float foot = H - 36, hd = 292, hh = 246; float h = H - (hr ? hh + 26 : 0) - (dy ? hd + 26 : 0) - (hr ? 24 : 0); s = lim(.7f, Math.min(h / 600, W / 1200), 1.35f);
        lantern(W - 235 * s, Math.max(40, h / 2 - 205 * s), 1.2f * s); float x = (W - 400 * s) / 2 + 20, room = W - 430 * s, y = h / 2 + 34 * s;
        text(m.time, x, y, 262 * s, ink, .5f, room, sh); text(m.date(), x, y + 108 * s, 80 * s, ac, .5f, room, sh); text(m.sky(), x, y + 196 * s, 60 * s, so, .5f, room, day ? 0 : 6);
        if (dy) { foot -= hd; days(36, foot, W - 72, hd, day, ink, ac, so); foot -= 26; } if (hr) { foot -= hh; hours(36, foot, W - 72, hh, day, ink, ac, so); }
        if (hr) m.tap("fresh", "تحديث الطقس", 36, foot, W - 72, H - 36 - foot);
    }
    int acc2(boolean day) { return day ? 0xFFC77A1E : acc; }
    void panel(float x, float y, float w, float h, boolean day) { g.fill(new P().round(x, y, w, h, 44), day ? 0x66FFFFFF : 0x9E080D14); }
    void hours(float x, float y, float w, float h, boolean day, int ink, int ac, int so) {
        panel(x, y, w, h, day); int n = Math.min(m.hours.size(), Math.max(3, Math.round(w / 185))); float d = (w - 30) / n;
        for (int i = 0; i < n; i++) { M.Hour q = m.hours.get(i); float c = x + w - 15 - d * (i + .5f); text(i == 0 ? "الآن" : q.at, c, y + 58, 50, i == 0 ? ac : so, .5f, d - 8, 0); weather(q.kind, c, y + 112, 1.15f, ink, acc2(day)); text(q.t + "°", c + 6, y + 212, 60, i == 0 ? ac : ink, .5f, 0, 0); }
    }
    void days(float x, float y, float w, float h, boolean day, int ink, int ac, int so) {
        panel(x, y, w, h, day); int n = Math.min(m.next.size(), Math.max(3, Math.round(w / 212))); float d = (w - 24) / n;
        for (int i = 0; i < n; i++) { M.Day q = m.next.get(i); float c = x + w - 12 - d * (i + .5f); text(q.name, c, y + 56, 50, so, .5f, d - 16, 0); text(q.date, c, y + 108, 42, ac); weather(q.kind, c, y + 162, 1.02f, ink, acc2(day)); text(q.hi + "°", c + 46, y + 258, 60, ink); text(q.lo + "°", c - 48, y + 256, 47, G.al(so, .8f)); }
    }

    // ---- 2. the cathedral front
    void clockRose(float cx, float cy, float R) {
        for (int i = 4; i > 0; i--) g.disc(cx, cy + R * .03f, R * 1.12f + i * R * .035f, 0x30000000);
        g.disc(cx, cy, R * 1.12f, ST); g.disc(cx, cy, R * 1.06f, DK); g.glow(cx, cy, R * 1.55f, G.mix(0xFFF2A24A, acc, .5f), .42f + .4f * beat()); int n = 12;
        for (int i = 0; i < n; i++) {
            P p = new P().petal(cx, cy, i * 2 * Math.PI / n, R * .36f, R * .93f, R * .139f, R * .285f); float l = 0; if (m.fx >= 0) { float d = Math.abs(i / 12f - m.fx * 1.15f); l = Math.max(0, 1 - d * 5); }
            g.fill(p, G.mix(G.mix(0xFFD8842C, acc, .45f), 0xFFFFF4D0, l)); g.line(p, 0xFF3A1E0C, R * .014f); double a = (i + .5) * 2 * Math.PI / n; g.disc(cx + R * .885f * (float) sin(a), cy - R * .885f * (float) cos(a), R * .05f, G.mix(0xFFD8842C, acc, .45f));
        }
        g.disc(cx, cy, R * .31f, 0xFF5A1622); double h = (m.hour % 12 + m.minute / 60.) * Math.PI / 6, q = m.minute * Math.PI / 30;
        for (int i = 0; i < 2; i++) { double a = i == 0 ? h : q; float l = R * (i == 0 ? .53f : .84f), w = R * (i == 0 ? .084f : .054f), x = cx + l * (float) sin(a), y = cy - l * (float) cos(a); g.seg(cx, cy, x, y, DK, w + R * .034f); g.seg(cx, cy, x, y, 0xFFFFF6E0, w); }
        g.disc(cx, cy, R * .08f, 0xFFFFF6E0); m.tap("hit", "الساعة", cx - R, cy - R, 2 * R, 2 * R);
    }
    /** The front of the church, 1200 by 712, standing with its foot at y. */
    void church(float cx, float y, float s) {
        g.save(); g.move(cx - 600 * s, y - 712 * s); g.zoom(s, s); int a = 0xFF6E685D, b = 0xFF2C2A27;
        for (int i = 0; i < 2; i++) {
            float x = i == 0 ? 170 : 1030; g.fill(new P().rect(x - 130, 360, 260, 356), G.down(100, 1100, a, b)); g.fill(new P().poly(x - 140, 364, x + 140, 364, x, 34), G.down(30, 364, 0xFF454C57, 0xFF1C2027)); g.seg(x, 38, x, 8, DK, 6); g.rect(x - 140, 356, 280, 14, ST);
            P p = new P().lancet(x, 640, 100, 220); g.fill(p, DK); g.glow(x, 590, 90, acc, .35f); g.line(p, ST, 5);
        }
        g.fill(new P().poly(290, 420, 910, 420, 600, 110), G.down(100, 1100, a, b)); g.fill(new P().rect(290, 418, 620, 298), G.down(100, 1100, a, b)); g.save(); g.clip(new P().poly(40, 370, 300, 370, 300, 410, 600, 110, 900, 410, 900, 370, 1160, 370, 1160, 716, 40, 716)); g.cover("stone", 0, 100, 1200, 620, .75f, 0); g.restore();
        g.line(new P().move(290, 420).to(600, 110).to(910, 420), ST, 9); g.restore(); clockRose(cx, y - 232 * s, 212 * s);
    }
    void facade() {
        sky(false); g.pic("fog", -W * .1f, H * .1f, W * 1.2f, H * .6f, .5f); String nice = m.ready ? m.temp + "° " + m.word : m.sky();
        if (W < 760) {
            if (H < 430) {
                if (W < 430) { clockRose(W / 2, H / 2, Math.min(W, H) * .40f); return; }
                float R = H * .39f; stone(0, 0, W, H, 0xFF575249, 0xFF262420); clockRose(W - R - 38, H / 2, R); float room = W - 2 * R - 90; text(m.time, 26 + room / 2, H * .54f, 150, IV, .5f, room, 6); text(m.dayName + " " + m.day, 26 + room / 2, H * .54f + 74, 50, acc, .5f, room, 5); return;
            }
            float s = Math.min(W / 640, (H - 130) / 640); boolean tall = H - 130 - 640 * s > 210; if (tall) { float mr = W * .17f; g.pic("moon", W - 2.3f * mr, 30, 2 * mr, 2 * mr, .55f); text(m.time, W / 2, (H - 130 - 640 * s) * .62f + 40, 190, IV, .5f, W - 70, 10); } g.rect(0, H - 128, W, 130, DK); church(W / 2, H - 126, s); g.rect(0, H - 130, W, 5, ST); text(m.ready ? m.dayName + "  " + m.temp + "°" : m.date(), W / 2, H - 44, 66, acc, .5f, W - 70, 0); return;
        }
        if (H < 940) {
            float s = H / (H < 430 ? 610 : 740), cx = W - 330 * s - (H < 430 ? 0 : 30); if (H > 430) town("city_b", H, Math.min(260, H * .36f), .75f);
            church(cx, H + (H < 430 ? 34 * s : 0), s); float room = cx - 320 * s - 50; if (H < 430) room = cx - 250 * s - 40; float x = 34 + room / 2, k = H < 430 ? .84f : lim(.6f, H / 700, 1.2f);
            g.fill(new P().rect(0, 0, room + 260, H), G.across(0, 0, room + 260, 0, 0xCC07090E, 0xB007090E, 0));
            text(m.time, x, H / 2 + 20 * k, 230 * k, IV, .5f, room, 8); text(m.date(), x, H / 2 + 110 * k, 72 * k, acc, .5f, room, 6); text(nice, x, H / 2 + 184 * k, 58 * k, IV, .5f, room, 6); return;
        }
        float band = 500, U = H - band, s = Math.min(W / 1200, U / 712); g.pic("moon", W * .5f + 330 * s, U - 640 * s, 170 * s, 170 * s, 1); town("city_b", U, 280 * s, .8f); church(W / 2, U, s); g.fill(new P().rect(0, U, W, band), G.down(U, H, 0xFF1A1815, 0xFF0E0D0C)); g.rect(0, U - 4, W, 8, ST);
        text(m.date(), W - 66, U + 96, 80, acc, 1, W * .52f, 0); text(nice, 66, U + 96, 76, IV, 0, W * .36f, 0); int n = Math.min(m.next.size(), Math.round(W / 240)); if (n == 0) { text("الأيام القادمة تظهر بعد اختيار المدينة", W / 2, U + 300, 60, IV, .5f, W - 120, 0); return; }
        float d = (W - 40) / n; for (int i = 0; i < n; i++) { M.Day q = m.next.get(i); float x = W - 20 - d * (i + .5f); g.pic(Sky.window(q.kind), x - 76, U + 124, 152, 224, 1); text(q.name, x, U + 402, 52, IV, .5f, d - 20, 0); text(q.hi + "°", x + 40, U + 470, 58, acc); text(q.lo + "°", x - 48, U + 468, 46, 0xFFA9A294); }
        m.tap("fresh", "تحديث الطقس", 0, U + 120, W, band - 120);
    }

    // ---- 3. the month as a rose window
    void month(float cx, float cy, float R, boolean num) {
        g.disc(cx, cy, R * 1.03f, ST); g.disc(cx, cy, R * 1.008f, DK); int n = m.days; int[] pal = { 0xFF2B3F98, 0xFF80203A, 0xFF2F7466, 0xFF9A6620 }; float in = R * .58f, wi = in * 6.283f / n * .86f, wo = (R * .80f) * 6.283f / n * .90f;
        for (int i = 0; i < n; i++) {
            double a = i * 2 * Math.PI / n; boolean on = i == m.day - 1, past = i < m.day - 1; float l = 0; if (m.fx >= 0) { float d = ((i - m.day + 1 + n) % n) / (float) n - m.fx * 1.2f; l = Math.max(0, 1 - Math.abs(d) * 7); }
            P p = new P().petal(cx, cy, a, in, R * .985f, wi, wo); int c = on ? 0xFFFFC766 : pal[i % 4]; if (past) c = G.mix(c, DK, .55f); g.fill(p, G.mix(c, 0xFFFFF0C0, l)); g.line(p, on ? 0xFFFFF2D0 : ST, R * (on ? .010f : .006f));
            if (num) text("" + (i + 1), cx + R * .835f * (float) sin(a), cy - R * .835f * (float) cos(a) + R * .034f, R * (on ? .112f : .096f), on ? 0xFF2A1206 : past ? 0xFF9A9184 : IV);
        }
        double a = (m.day - 1) * 2 * Math.PI / n; g.glow(cx + R * .8f * (float) sin(a), cy - R * .8f * (float) cos(a), R * .34f, 0xFFFFC766, .5f + .4f * beat()); g.disc(cx, cy, in * .955f, 0xFF12100E); g.ring(cx, cy, in * .945f, BR, R * .01f); m.tap("hit", "تقويم الشهر", cx - R, cy - R, 2 * R, 2 * R);
    }
    void rose() {
        stone(0, 0, W, H, 0xFF3C3832, 0xFF171513); String mon = m.month + " " + m.year;
        if (W >= 760 && H < W * .82f) {
            float R = H / 2 - (H < 430 ? 16 : 34), cx = W - R - (H < 430 ? 26 : 44), room = cx - R - 90, x = 44 + room / 2, k = lim(.6f, H / 640, 1.25f); month(cx, H / 2, R, R > 280);
            if (R > 280) { text("" + m.day, cx, H / 2 + R * .12f, R * .46f, IV); text(m.month, cx, H / 2 + R * .33f, R * .17f, acc, .5f, R, 0); } else text("" + m.day, cx, H / 2 + R * .17f, R * .56f, IV);
            text(m.time, x, H / 2 + 14 * k, 240 * k, IV, .5f, room, 0); text(H < 430 ? m.date() : m.dayName, x, H / 2 + 112 * k, 84 * k, acc, .5f, room, 0); if (H >= 430) text(m.sky(), x, H / 2 + 200 * k, 60 * k, 0xFFCFC6B6, .5f, room, 0); return;
        }
        if (W < 760 && H < 430) { float R = H / 2 - 16; if (W < 430) { R = Math.min(W, H) / 2 - 14; month(W / 2, H / 2, R, false); text("" + m.day, W / 2, H / 2 + R * .18f, R * .58f, IV); return; } float cx = W - R - 24, room = cx - R - 40; month(cx, H / 2, R, false); text("" + m.day, cx, H / 2 + R * .17f, R * .56f, IV); text(m.time, 20 + room / 2, H * .55f, 140, IV, .5f, room, 0); text(m.dayName, 20 + room / 2, H * .55f + 72, 54, acc, .5f, room, 0); return; }
        if (W < 760 && H - W > 300) { float R = W / 2 - 30, y = 2 * R + 60, h = H - y; month(W / 2, R + 28, R, false); text("" + m.day, W / 2, R + 28 + R * .10f, R * .5f, IV); text(m.month, W / 2, R + 28 + R * .32f, R * .18f, acc, .5f, R, 0); text(m.time, W / 2, y + h * .40f, 180, IV, .5f, W - 70, 0); text(m.dayName, W / 2, y + h * .62f, 70, acc, .5f, W - 80, 0); text(m.sky(), W / 2, y + h * .84f, 56, 0xFFCFC6B6, .5f, W - 80, 0); return; }
        float foot = H - W > 60 ? Math.min(150, H - W) : 0, R = Math.min(W / 2 - 34, (H - foot) / 2 - 30), cy = (H - foot) / 2 + (foot > 0 ? 8 : 0), in = R * .58f; month(W / 2, cy, R, R > 380);
        text(m.time, W / 2, cy - in * .02f, in * .56f, IV, .5f, in * 1.6f, 0); text(m.dayName + (foot > 0 ? "" : " " + m.day), W / 2, cy + in * .32f, in * .28f, acc, .5f, in * 1.55f, 0); if (R > 280) text(m.sky(), W / 2, cy + in * .62f, in * .2f, 0xFFCFC6B6, .5f, in * 1.25f, 0);
        if (foot > 0) text(mon, W / 2, H - foot * .34f, Math.min(84, foot * .62f), IV, .5f, W - 100, 0);
    }

    // ---- 4. the belfry
    void belfry() {
        boolean strip = H < 430, small = W < 760; int n = small ? (strip ? 1 : 3) : W > 1080 ? 5 : 3; float x0, x1 = W - 22, foot, room = 0;
        if (strip) { room = small ? (W < 430 ? 0 : W - H * .62f - 30) : 400; x0 = room + 16; foot = H - 14; } else { x0 = 22; foot = H - (small ? 128 : 150); }
        int first = n == 5 ? 0 : (int) lim(0, m.track - n / 2, 5 - n); float d = (x1 - x0) / n, aw = Math.min(d - 22, (foot - 14) * .86f), ah = foot - 18; g.fill(new P().rect(0, 0, W, H), G.down(0, H, top, G.mix(bot, 0xFF6A7C98, .45f))); g.pic("fog", 0, foot * .4f, W, foot * .6f, .7f); if (!strip) town("city_b", foot, Math.min(240, H * .34f), .8f);
        P holes = new P().rect(-20, -20, W + 40, H + 40).holes(); float ring = -1;
        for (int i = 0; i < n; i++) {
            int t = first + i; float x = x1 - d * (i + .5f), k = Math.min(aw / 214f, ah / 330f) * (n == 5 ? 1 - .05f * i : 1), by = foot - ah + ah * .13f; boolean on = t == m.track; if (m.fx >= 0) on = on || Math.round(m.fx * 4) == t;
            if (on) g.glow(x, by + 120 * k, 190 * k, acc, m.playing || m.fx >= 0 ? .85f : .45f); g.seg(x, by - ah * .06f, x, by + 20 * k, DK, 12 * k);
            if (on && m.playing && m.moving && m.fx < 0) m.moves.add(new M.Spot("bell", "", x - 110 * k, by, 220 * k, 220 * k));
            else { g.save(); g.move(x, by + 14 * k); g.turn(on && m.fx >= 0 ? .24 * sin(m.fx * 20) : on && m.playing ? .2 : 0); g.pic(on ? "bell_on" : "bell_off", -110 * k, -14 * k, 220 * k, 220 * k, 1); g.restore(); }
            holes.lancet(x, foot, aw, ah); m.tap("track:" + t, M.TRACKS[t], x - d / 2, 0, d, foot);
        }
        g.save(); g.clip(holes); g.fill(new P().rect(0, 0, W, H), G.down(0, H, 0xFF625D53, 0xFF302D29)); g.cover("stone", 0, 0, W, H, .8f, 0); g.restore();
        for (int i = 0; i < n; i++) { float x = x1 - d * (i + .5f); P p = new P().lancet(x, foot, aw, ah); inner(p, 9); g.line(p, ST, 6); if (i > 0) quat(x + d / 2, foot - ah + 26, Math.min(17, (d - aw) * .5f + 5), 0xFF1A1816); }
        if (!strip) { bar("belfry", H - foot, 0xFF12100E); return; }
        g.rect(x0 - 10, foot, W, H - foot, 0xFF7A7364); if (room == 0) return;
        float c = room / 2 + 12; text(m.title, c, H * .42f, small ? 54 : 66, IV, .5f, room - 26, 6); toggle(c, H * .71f, small ? 42 : 48, acc, INK); if (!small) { step("prev", c - 116, H * .71f, 19, IV); step("next", c + 116, H * .71f, 19, IV); }
    }

    // ---- 5. the stage
    void stage() {
        boolean strip = H < 430, small = W < 760; float bh = strip ? 0 : small ? 124 : Math.min(150, H * .22f), sw = strip && W >= 430 ? (small ? W * .5f : W * .56f) : W, sx = W - sw, sh = H - bh, op = lim(0, m.open, 1); op = op * op * (3 - 2 * op);
        float cx = sx + sw / 2, aw = sw - Math.max(56, sw * .11f), ah = sh - 24, rise = Math.min(aw * .27f, ah * .55f); g.save(); g.clip(new P().rect(sx, 0, sw, sh)); g.cover("stage", sx, 0, sw, sh, 1, .8f);
        float edge = sw / 2 * (1 - op) + op * (sw - aw) / 2 + op * aw * .13f; int f = op > .7f ? 6 : 11;
        for (int k = 0; k < 2; k++) { for (int i = 0; i < f; i++) { float w = edge / f, x = k == 0 ? sx + w * i : sx + sw - w * (i + 1); g.fill(new P().rect(x, 0, w + 1, sh), G.across(x, 0, x + w, 0, 0xFF2E0510, 0xFF92182E, 0xFF2E0510)); } if (op > .02f) { float x = k == 0 ? sx + edge : sx + sw - edge; g.fill(new P().rect(k == 0 ? x : x - 26, 0, 26, sh), G.across(k == 0 ? x : x - 26, 0, k == 0 ? x + 26 : x, 0, k == 0 ? 0x99000000 : 0, k == 0 ? 0 : 0x99000000)); } }
        P hole = new P().rect(sx - 10, -10, sw + 20, sh + 20).holes().arch(cx, sh + 20, aw, ah + 20, rise), rim = new P().arch(cx, sh + 20, aw, ah + 20, rise); inner(rim, 14); g.save(); g.clip(hole); g.fill(new P().rect(sx, 0, sw, sh), G.down(0, sh, 0xFF52361F + 0x000004, 0xFF1C100A)); g.cover("wood", sx, 0, sw, sh, .8f, 0); g.restore(); g.line(rim, BR, 7); g.restore();
        float q = Math.min(rise * .30f, 54); if (q > 16) for (int k = -1; k < 2; k += 2) { float x = cx + k * (sw / 2 - q * 1.55f); g.ring(x, q * 1.6f, q, BR, 4); quat(x, q * 1.6f, q * .78f, 0xFF0C0604); }
        if (!strip) { m.tap("toggle", "الستارة", sx, 0, sw, sh); bar("stage", bh, 0xFF120A08); return; }
        if (sw == W) { g.disc(cx, H / 2 + 14, 60, acc); icon(m.playing ? "pause" : "play", cx, H / 2 + 14, 25, INK); m.tap("toggle", "الستارة", 0, 0, W, H); return; }
        g.fill(new P().rect(0, 0, sx, H), G.down(0, H, 0xFF24150D, 0xFF120A08)); g.rect(sx - 3, 0, 6, H, BR); m.tap("toggle", "الستارة", sx, 0, sw, sh); float c = sx / 2; text(m.title, c, H * .42f, small ? 54 : 70, IV, .5f, sx - 40, 0); toggle(c, H * .71f, small ? 42 : 48, acc, INK); if (!small) { step("prev", c - 124, H * .71f, 19, IV); step("next", c + 124, H * .71f, 19, IV); }
    }

    // ---- 6. ravens on the wires
    void bird(float x, float y, float k, int d, int c) { g.save(); g.move(x, y); g.zoom(k * d, k); g.fill(new P().move(26, -34).to(40, -30).to(27, -25).curve(26, -8, 10, 2, -8, 2).to(-40, 16).to(-34, 4).curve(-26, -18, -8, -26, 6, -30).curve(8, -46, 24, -46, 26, -34).close(), c); g.restore(); }
    void fly(float x, float y, float k, double turn, float f, int c) {
        if (Math.abs(f) < .15f) f = .15f; float u = -34 * f; g.save(); g.move(x, y); g.turn(turn); g.zoom(k, k);
        g.fill(new P().move(30, 0).curve(18, -9, -10, -9, -26, -3).to(-48, -9).to(-40, 0).to(-48, 9).to(-26, 4).curve(-8, 10, 18, 9, 30, 0).close(), c); g.fill(new P().move(12, -4).curve(4, u * .8f - 6, -14, u * 1.25f, -34, u * 1.5f).curve(-22, u * .7f, -18, u * .2f, -14, 0).close(), c); g.restore();
    }
    static final int[] NOTE = { 3, 2, 2, 1, 0, 1, 3, 2, 4, 2, 1, 0, 2, 3, 1, 0, 2, 4, 3, 2 };
    void ravens() {
        boolean strip = H < 430, small = W < 760, one = strip && W < 430; float bh = one ? 0 : small ? 112 : lim(118, H * .22f, 160), F = H - bh; g.fill(new P().rect(0, 0, W, H), G.down(0, F, top, bot, G.mix(bot, 0xFFC08A74, .62f)));
        float mr = Math.min(Math.min(F * .29f, 190), W * .22f); g.glow(W * .78f, F * .42f, mr * 2.1f, 0xFFF0B070, .4f); g.pic("moon", W * .78f - mr, F * .42f - mr, 2 * mr, 2 * mr, 1); town("city_b", F + 2, Math.min(270, F * .52f), .95f); g.pic("fog", 0, F * .5f, W, F * .5f, .5f);
        int n = 5; float y0 = F * (strip ? .20f : .17f), dy = F * (strip ? .17f : .142f), sag = 26, k = lim(.5f, F / 460, 1.35f) * (strip ? .9f : 1); if (one) { n = 2; y0 = F * .56f; dy = F * .24f; k = 1.5f; }
        for (int i = 0; i < n; i++) { P p = new P().move(-10, y0 + i * dy); p.curve(W * .3f, y0 + i * dy + sag * 1.3f, W * .7f, y0 + i * dy + sag * 1.3f, W + 10, y0 + i * dy); g.line(p, INK, 3.6f); }
        if (one) { if (m.playing) fly(W * .5f, F * .42f, 1.7f, -.3, .9f, INK); else bird(W * .5f, y0 + 14, 1.8f, 1, INK); m.tap("toggle", "تشغيل أو إيقاف", 0, 0, W, H); return; }
        int c = Math.max(4, Math.round((W - 120) / (72 * Math.max(.85f, k)))); c = Math.min(c, NOTE.length); float d = (W - 130) / c, gone = m.playing || m.pos > 0 ? m.pos * c : 0; int last = -1;
        for (int i = 0; i < c; i++) {
            float x = 65 + d * (i + .5f), t = x / W, y = y0 + NOTE[i] * dy + sag * 4 * t * (1 - t) * .97f - 2; float up = m.fx >= 0 ? lim(0, m.fx * 1.5f - .03f * i % .3f, 1.2f) : 0;
            if (up > 0) fly(x + up * 60 * (i % 2 == 0 ? 1 : -1), y - 30 * k - up * (F * .8f), k * 1.05f, -.5, (float) sin(m.fx * 26 + i), INK);
            else if (i + .5f < gone) { last = i; float a = (gone - i) / c; if (m.moving && m.playing && i + 1.5f >= gone) m.moves.add(new M.Spot("raven", "", x - 70 * k, y - 115 * k, 140 * k, 140 * k)); else fly(x + 14, Math.max(28 * k, y - 42 * k - 70 * a), k * (1.02f - .25f * a), -.5, i % 3 == 0 ? .5f : 1f, INK); }
            else bird(x, y, k, i % 3 == 0 ? -1 : 1, INK);
        }
        m.tap("hit", "الغربان", 0, 0, W, F); bar("ravens", bh, INK);
    }

    // ---- 7. the wheel of the night
    static final int[][] GLASS = { { 0xFFC8542E, 0xFFF4AC5C }, { 0xFF4E7C86, 0xFFB4DAD6 }, { 0xFF23357E, 0xFF6884DC }, { 0xFF6E3470, 0xFFCB8AAA } }; static final int[] LAY = { 0xFF5FA0D0, 0xFF9FC4C0, 0xFFF08A3A, 0xFFE9C67E };
    void fan(float cx, float cy, float R, boolean names) {
        g.fill(new P().arc(cx, cy, R * 1.04f, Math.PI, 2 * Math.PI, false).close(), DK); g.line(new P().arc(cx, cy, R * 1.04f, Math.PI, 2 * Math.PI, false), ST, R * .014f); float in = R * .47f;
        for (int i = 0; i < 4; i++) {
            double a = -(i + .5) * Math.PI / 4; boolean on = M.WATCH[i] == m.track; for (int j = -1; j < 2; j++) { P p = new P().petal(cx, cy, a + j * Math.PI / 12 + Math.PI / 2, in, R, R * .112f, R * .236f); G.Wash w = new G.Wash(); w.round = true; w.x0 = cx; w.y0 = cy; w.x1 = R; float d = on ? 0 : .5f; w.col = new int[] { G.mix(GLASS[i][1], DK, d), G.mix(GLASS[i][1], DK, d), G.mix(GLASS[i][0], DK, d) }; w.at = new float[] { 0, .46f, 1 }; g.fill(p, w); g.line(p, on ? 0xFFE9C67E : ST, R * .010f); }
            float x = cx + R * .73f * (float) cos(a), y = cy + R * .73f * (float) sin(a); if (on) g.glow(x, y, R * .36f, 0xFFFFFFFF, m.playing ? .34f : .16f); if (names) text(M.WATCHES[i], x, y + R * .03f, R * .118f, on ? 0xFFFFFFFF : 0xFFE6DCCB, .5f, R * .36f, 10); m.tap("track:" + M.WATCH[i], M.WATCHES[i], x - R * .25f, y - R * .25f, R * .5f, R * .5f);
        }
        P p = new P().arc(cx, cy, in, Math.PI, 2 * Math.PI, false).close(); g.fill(p, 0xFF12100E); g.line(p, ST, R * .010f);
    }
    void layer(int i, float x, float y, float w, float h, boolean name) {   // one window of the mixer; y is its foot
        P o = new P().lancet(x, y, w, h), q = new P().lancet(x, y - w * .04f, w * .9f, h - w * .09f); g.fill(o, 0xFF0A0908); g.save(); g.clip(q); float s = h / 5;
        for (int k = 0; k < 5; k++) { float t = y - s * (k + 1); g.rect(x - w / 2, t, w, s, k < m.level[i] ? G.mix(LAY[i], DK, .07f * k) : 0xFF2A2830); g.rect(x - w / 2, t, w, Math.max(3, w * .022f), 0xFF0A0908); }
        g.rect(x - w * .012f, y - h, w * .024f, h, 0xFF0A0908); g.seg(x - w * .45f, y, x + w * .45f, y - h, 0x88000000, w * .014f); g.seg(x + w * .45f, y, x - w * .45f, y - h, 0x88000000, w * .014f); g.restore(); g.line(o, m.level[i] > 0 ? 0xFFB9AE98 : ST, Math.max(4, w * .028f)); if (name) text(M.LAYERS[i], x, y + 72, 62, IV, .5f, w + 2, 0); m.tap("level:" + i, M.LAYERS[i], x - w / 2 - 9, y - h, w + 18, h + (name ? 90 : 0));
    }
    void controls(float cx, float cy, float r, float gap) { toggle(cx, cy, r, acc, INK); if (gap > 0) { step("prev", cx - gap, cy, r * .44f, IV); step("next", cx + gap, cy, r * .44f, IV); } }
    void wheel() {
        stone(0, 0, W, H, 0xFF3C3832, 0xFF171513); String t = m.title;
        if (W < 760) {
            if (H < 430) { if (W < 430) { float R = Math.min(W / 2 - 12, H * .72f), y = H / 2 + R * .5f; fan(W / 2, y, R, false); m.taps.clear(); toggle(W / 2, y - 34, 50, acc, INK); return; } for (int i = 0; i < 4; i++) layer(i, W - 26 - (W - 200) / 4 * (i + .5f), H - 24, (W - 200) / 4 - 16, H - 48, false); toggle(90, H / 2, 52, acc, INK); return; }
            float R = Math.min(W / 2 - 24, H * .52f), y = 40 + R; fan(W / 2, y, R, true); text(t, W / 2, y - R * .12f, R * .17f, IV, .5f, R * .8f, 0); g.rect(0, y, W, 6, ST); float rest = H - y; if (rest < 300) controls(W / 2, y + rest / 2 + 4, Math.min(52, rest * .34f), 130); else { controls(W / 2, y + 90, 48, 130); for (int i = 0; i < 4; i++) layer(i, W - 20 - (W - 40) / 4 * (i + .5f), H - 26, (W - 40) / 4 - 18, rest - 210, false); } return;
        }
        if (H < 430) { float w = Math.min(170, W * .125f), d = w + 22; for (int i = 0; i < 4; i++) layer(i, W - 30 - d * (i + .5f), H - 24, w, H - 48, false); float room = W - 60 - 4 * d, c = 30 + room / 2; text(t, c, H * .42f, 70, IV, .5f, room - 20, 0); controls(c, H * .71f, 48, 130); return; }
        if (H < W * .82f) {
            float R = Math.min(W * .27f, H - 190), cx = W - R - 50, cy = (H - R - 150) / 2 + R; fan(cx, cy, R, true); text(t, cx, cy - R * .12f, R * .17f, IV, .5f, R * .8f, 0); g.rect(cx - R * 1.06f, cy, R * 2.12f, 6, ST); controls(cx, cy + 74, 48, 130);
            float room = cx - R * 1.06f - 50, d = room / 4; for (int i = 0; i < 4; i++) layer(i, 30 + room - d * (i + .5f), H - 116, d - 18, Math.min(H - 170, d * 3.2f), true); return;
        }
        float low = lim(380, H * .42f, 620), R = Math.min(W / 2 - 40, H - low - 60), cy = H - low - (H - low - R - 40) / 2 + 10; if (cy > H - low + 10) cy = H - low; fan(W / 2, cy, R, true); g.rect(0, cy, W, 14, 0xFF7A7364);
        text(t, W / 2, cy - R * .20f, R * .155f, IV, .5f, R * .72f, 0); controls(W / 2, cy - R * .082f, R * .078f, R * .2f); float d = (W - 60) / 4, lh = H - cy - 165; for (int i = 0; i < 4; i++) layer(i, W - 30 - d * (i + .5f), H - 112, Math.min(d - 60, lh * .62f), lh, true);
    }

    // ---- 8. the chandelier
    void candle(float x, float y, float k, boolean on) {
        g.fill(new P().rect(x - 9 * k, y - 66 * k, 18 * k, 60 * k), G.across(x - 9 * k, 0, x + 9 * k, 0, 0xFFF4EAD0, 0xFFBFB08E)); g.fill(new P().round(x - 18 * k, y - 10 * k, 36 * k, 14 * k, 6 * k), BR); if (!on) { g.seg(x, y - 66 * k, x + 3 * k, y - 80 * k, 0xFF6A6058, 4 * k); return; }
        float f = .56f * k * (1 + .4f * beat()), fy = y - 64 * k; g.glow(x, fy - 26 * k, 92 * k, G.mix(0xFFFFB850, acc, .3f), .5f + .3f * beat()); if (m.moving && m.fx < 0 && m.moves.size() < 7) m.moves.add(new M.Spot("flame", "", x - 50 * f, fy - 104 * f, 100 * f, 120 * f)); else g.pic("flame0", x - 50 * f, fy - 104 * f, 100 * f, 120 * f, 1);
    }
    void chandelier(float cx, float y, float r, float k, int n, int lit) {   // y is the height of the ring
        g.glow(cx, y - 60 * k, r * 1.5f, G.mix(0xFFF09A3C, acc, .3f), .5f * lit / n + .1f); int e = 0xFF5E4E3A; float t = y - 176 * k; g.seg(cx, -10, cx, t, e, 7 * k); g.ring(cx, t + 4 * k, 14 * k, e, 6 * k); for (int s = -1; s < 2; s += 2) { g.seg(cx, t + 18 * k, cx + s * r * .94f, y - 10 * k, e, 4 * k); g.seg(cx, t + 18 * k, cx + s * r * .47f, y + 6 * k, e, 4 * k); }
        float ry = Math.min(r * .22f, 52 * k); g.line(new P().oval(cx, y, r, ry, 0, 2 * Math.PI, false), 0xFF6A4A22, 17 * k); g.line(new P().oval(cx, y - 2 * k, r, ry, 0, 2 * Math.PI, false), BR, 10 * k); quat(cx, y + ry + 18 * k, 20 * k, BR);
        for (int i = 0; i < n; i++) { float u = n == 1 ? 0 : -1 + 2f * i / (n - 1); candle(cx - u * r, y + ry * (float) Math.sqrt(Math.max(0, 1 - u * u)), k, i < lit); }
        m.tap("hit", "الشموع", cx - r, Math.max(0, y - 170 * k), 2 * r, 230 * k);
    }
    void candles() {
        g.fill(new P().rect(0, 0, W, H), G.down(0, H, G.mix(top, 0xFF1E1820, .5f), 0xFF0A0709)); boolean strip = H < 430, small = W < 760; String pc = m.battery + "%", w = m.charging ? "يشحن الآن" : "البطارية";
        if (strip && W < 430) { float k = H / 210; g.fill(new P().lancet(W / 2, H + 10, W * .8f, H * .96f), 0x59463C4A); g.glow(W / 2, H * .3f, H * .6f, acc, .5f); candle(W / 2, H * .60f, k * .95f, m.battery > 5); text(pc, W / 2, H - 28, 84, IV, .5f, W - 40, 8); m.tap("hit", "الشمعة", 0, 0, W, H); return; }
        if (strip) { int n = small ? 5 : 10; int lit = (int) Math.ceil(m.battery / 100. * n); float room = small ? 220 : 330, k = H / 300, d = (W - room - 50) / n; g.glow(room + (W - room) / 2, H * .35f, W * .45f, G.mix(0xFFF09A3C, acc, .3f), .42f); g.fill(new P().round(room + 6, H * .74f, W - room - 34, 16, 8), BR); for (int i = 0; i < n; i++) { float x = W - 34 - d * (i + .5f); g.seg(x, H * .75f, x, H + 9, 0xFF6A4A22, 8); candle(x, H * .74f, k, i < lit); } m.tap("hit", "الشموع", room, 0, W - room, H); text(pc, 20 + room / 2, H * .55f, small ? 96 : 140, IV, .5f, room, 0); text(w, 20 + room / 2, H * .55f + 80, small ? 48 : 60, acc, .5f, room, 0); return; }
        int n = small ? 7 : 11, lit = (int) Math.ceil(m.battery / 100. * n); float k = Math.min(W / (small ? 600f : 1050f), H / (small ? 600f : 620f)), r = Math.min(W / 2 - 74 * k, small ? 1e9f : 470 * k), y = Math.max(296 * k, H - 304 * k); if (H > 760) y = H * .5f;
        g.fill(new P().lancet(W / 2, H + 20, Math.min(W * .8f, H * .9f), H - 6), 0x59463C4A); chandelier(W / 2, y, r, k, n, lit); float z = Math.min(150 * k, H * .22f); text(pc, W / 2, H - 116 * k, z, IV, .5f, W - 80, 8); text(w, W / 2, H - 40 * k, 60 * k, acc, .5f, W - 80, 6);
    }
}
