import app.lastlantern.core.*; import java.awt.*; import java.awt.geom.*; import java.awt.image.*; import java.io.*; import javax.imageio.ImageIO;
/** Draws the pictures of the project page: "gallery" for one of each design, "demo" for the frames of the animation, "app" for the screens. */
public class Pages {
    static void save(BufferedImage b, String n) throws IOException { ImageIO.write(b, "png", new File("png/" + n + ".png")); }
    static double ease(double t) { t = Math.max(0, Math.min(1, t)); return t * t * (3 - 2 * t); }
    static float tap(int f, int at) { return f >= at && f < at + 14 ? (f - at + 1) / 15f : -1; }
    static void widget(Graphics2D g, String k, float w, float h, float x, float y, float px, int f, int tap) { M m = Bench.model(); m.moving = true; m.fx = tap(f, tap); m.pos = .22f + f * .0042f; if (k.equals("stage")) m.open = (float) ease((f - 30) / 24.); g.drawImage(Bench.draw(k, m, w, h, px * 2), new AffineTransform(.5, 0, 0, .5, x, y), null); }
    static Graphics2D board(BufferedImage o) { Graphics2D g = o.createGraphics(); g.setRenderingHint(RenderingHints.KEY_INTERPOLATION, RenderingHints.VALUE_INTERPOLATION_BICUBIC); g.setRenderingHint(RenderingHints.KEY_ANTIALIASING, RenderingHints.VALUE_ANTIALIAS_ON); g.setPaint(new LinearGradientPaint(0, 0, 0, o.getHeight(), new float[] { 0, 1 }, new Color[] { new Color(0x1B2130), new Color(0x0B0D14) })); g.fill(new Rectangle(o.getWidth(), o.getHeight())); return g; }
    public static void main(String[] a) throws Exception {
        System.setProperty("java.awt.headless", "true"); new File("png").mkdirs();
        if (a[0].equals("gallery")) for (String k : Art.KEYS) save(Bench.draw(k, Bench.model(), 1200, 700, .5f), "t_" + k);
        if (a[0].equals("demo")) for (int f = 0; f < 108; f++) {
            Bench.frame = f; BufferedImage o = new BufferedImage(1280, 756, 1); Graphics2D g = board(o); widget(g, "lamp", 1200, 700, 20, 20, .3333f, f, 10); widget(g, "ravens", 1200, 700, 440, 20, .3333f, f, -99); widget(g, "stage", 1200, 700, 860, 20, .3333f, f, -99); widget(g, "facade", 1200, 1389, 20, 273, .3333f, f, 34); widget(g, "rose", 1200, 1389, 860, 273, .3333f, f, 78); widget(g, "belfry", 1200, 330, 440, 273, .3333f, f, 56); widget(g, "wheel", 1200, 999, 440, 403, .3333f, f, 92); save(o, String.format("demo%03d", f)); g.dispose();
        }
    }
}
