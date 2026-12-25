package app.lastlantern;
import android.content.Context; import android.content.res.ColorStateList; import android.graphics.*; import android.graphics.drawable.*; import android.view.*; import android.widget.*;
/** The parts that the app's own pages are built from. */
final class Ui {
    static final int BG = 0xFF0C1119, CARD = 0xFF161D28, EDGE = 0xFF2A3442, INK = 0xFFF1E7D2, SOFT = 0xFFA9B4BE, AM = 0xFFF2B65C, DARK = 0xFF17110A;
    final Context c; final float d; Ui(Context c) { this.c = c; d = c.getResources().getDisplayMetrics().density; }
    int px(float dp) { return Math.round(dp * d); }
    TextView text(String s, float sp, int col, String face) { TextView t = new TextView(c); t.setText(s); t.setTextSize(sp); t.setTextColor(col); t.setTypeface(Pen.face(c, face)); t.setTextDirection(View.TEXT_DIRECTION_RTL); t.setTextAlignment(View.TEXT_ALIGNMENT_VIEW_START); return t; }
    TextView body(String s) { TextView t = text(s, 15, SOFT, "messiri"); t.setTypeface(Typeface.create("sans-serif", Typeface.NORMAL)); t.setLineSpacing(0, 1.15f); return t; }
    LinearLayout col() { LinearLayout l = new LinearLayout(c); l.setOrientation(LinearLayout.VERTICAL); return l; }
    LinearLayout row() { LinearLayout l = new LinearLayout(c); l.setGravity(Gravity.CENTER_VERTICAL); return l; }
    static LinearLayout.LayoutParams lp(int w, int h, float weight, int top) { LinearLayout.LayoutParams p = new LinearLayout.LayoutParams(w, h, weight); p.topMargin = top; return p; }
    LinearLayout.LayoutParams full(float top) { return lp(-1, -2, 0, px(top)); }
    Drawable box(int fill, int line, float r) { GradientDrawable g = new GradientDrawable(); g.setColor(fill); g.setCornerRadius(r * d); if (line != 0) g.setStroke(Math.max(1, px(1)), line); return g; }
    Drawable press(Drawable g, float r) { return new RippleDrawable(ColorStateList.valueOf(0x33F2B65C), g, box(0xFFFFFFFF, 0, r)); }
    LinearLayout card(LinearLayout in, String title) { LinearLayout l = col(); l.setPadding(px(18), px(16), px(18), px(18)); l.setBackground(box(CARD, EDGE, 26)); in.addView(l, full(14)); if (title != null) l.addView(text(title, 23, INK, "ruqaa")); return l; }
    /** strong: the one filled button of a group. */
    TextView button(String s, boolean strong, View.OnClickListener on) { TextView t = text(s, 16, strong ? DARK : INK, "messiri"); t.setGravity(Gravity.CENTER); t.setTextAlignment(View.TEXT_ALIGNMENT_GRAVITY); t.setMinHeight(px(48)); t.setPadding(px(18), px(6), px(18), px(6)); t.setBackground(press(box(strong ? AM : 0, strong ? 0 : 0xFF5A6675, 24), 24)); t.setOnClickListener(on); t.setAccessibilityDelegate(asButton); return t; }
    static final View.AccessibilityDelegate asButton = new View.AccessibilityDelegate() { @Override public void onInitializeAccessibilityNodeInfo(View v, android.view.accessibility.AccessibilityNodeInfo i) { super.onInitializeAccessibilityNodeInfo(v, i); i.setClassName("android.widget.Button"); } };
    interface Picked { void at(int i); }
    /** A choice of one: the names side by side, in as many rows as they need. */
    void choice(LinearLayout in, String title, String[] names, int now, final Picked on) {
        TextView h = text(title, 16, SOFT, "messiri"); in.addView(h, full(16)); int per = names.length == 4 ? 2 : names.length; LinearLayout r = null; final TextView[] all = new TextView[names.length];
        for (int i = 0; i < names.length; i++) { if (i % per == 0) { r = row(); in.addView(r, full(6)); } final int k = i; TextView b = button(names[i], false, new View.OnClickListener() { @Override public void onClick(View v) { for (int q = 0; q < all.length; q++) mark(all[q], q == k); on.at(k); } }); b.setPadding(px(6), px(6), px(6), px(6)); all[i] = b; mark(b, i == now); LinearLayout.LayoutParams p = lp(0, -2, 1, 0); p.setMarginStart(i % per == 0 ? 0 : px(8)); r.addView(b, p); }
    }
    private void mark(TextView t, boolean on) { t.setSelected(on); t.setTextColor(on ? DARK : INK); t.setBackground(press(box(on ? AM : 0, on ? 0 : 0xFF3C4756, 24), 24)); }
    void flip(LinearLayout in, String title, String more, boolean now, final Picked on) {
        LinearLayout r = row(), t = col(); t.addView(text(title, 17, INK, "messiri")); if (more != null) t.addView(body(more), full(2)); r.addView(t, lp(0, -2, 1, 0)); final Switch w = new Switch(c); w.setChecked(now); w.setContentDescription(title); int[][] st = { { android.R.attr.state_checked }, {} }; w.setThumbTintList(new ColorStateList(st, new int[] { AM, 0xFF8C97A3 })); w.setTrackTintList(new ColorStateList(st, new int[] { 0xFF9A7434, 0xFF3C4756 })); w.setMinHeight(px(48)); r.addView(w); in.addView(r, full(14));
        w.setOnCheckedChangeListener(new CompoundButton.OnCheckedChangeListener() { @Override public void onCheckedChanged(CompoundButton b, boolean v) { on.at(v ? 1 : 0); } }); r.setOnClickListener(new View.OnClickListener() { @Override public void onClick(View v) { w.toggle(); } });
    }
}
