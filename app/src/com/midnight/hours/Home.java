package com.midnight.hours;
import android.app.*; import android.appwidget.AppWidgetManager; import android.content.*; import android.database.Cursor; import android.graphics.*; import android.graphics.drawable.*; import android.net.Uri; import android.os.*; import android.provider.OpenableColumns; import android.view.*; import android.widget.*;
/** The one screen: designs, city, unit, music, sound. */
public class Home extends Activity {
    private LinearLayout page; private float dp; private Typeface face; private EditText city; private TextView place; private Button[] songs = new Button[4]; private Button play;
    private int px(float v) { return Math.round(v * dp); }
    @Override protected void onCreate(Bundle s) {
        super.onCreate(s); dp = getResources().getDisplayMetrics().density; Draw.looks(this); face = Typeface.createFromAsset(getAssets(), "ruqaa.ttf");
        ScrollView v = new ScrollView(this); page = new LinearLayout(this); page.setOrientation(LinearLayout.VERTICAL); page.setPadding(px(18), px(22), px(18), px(40)); page.setLayoutDirection(View.LAYOUT_DIRECTION_RTL); v.addView(page); setContentView(v);
        head("منتصف الليل", 40);
        head("الطقس", 26); place = line(""); LinearLayout r = row(); city = new EditText(this); city.setHint("اكتب اسم مدينتك"); city.setSingleLine(true); city.setTextColor(0xFFF3E6D0); city.setHintTextColor(0xFF8A7C68); r.addView(city, new LinearLayout.LayoutParams(0, -2, 1));
        r.addView(button("حفظ", new View.OnClickListener() { public void onClick(View x) { saveCity(); } }));
        toggle("درجة الحرارة بالفهرنهايت", "f", false);
        head("الموسيقى", 26); play = button("", new View.OnClickListener() { public void onClick(View x) { Music.send(Home.this, "toggle"); later(); } }); page.addView(play);
        for (int i = 0; i < 4; i++) { final int n = i; songs[i] = button("", new View.OnClickListener() { public void onClick(View x) { if (n == 3) pick(); else { Store.p(Home.this).edit().putInt("track", n).commit(); Music.send(Home.this, "play"); later(); } } }); page.addView(songs[i]); }
        toggle("أصوات الضربات", "sfx", true); toggle("الحركة المستمرة", "move", true);
        head("التصاميم", 26); line("اضغط على تصميم لإضافته إلى الشاشة الرئيسية");
        for (final Draw.Look k : Draw.looks(this).values()) {
            TextView t = line(k.name); t.setTypeface(face); t.setTextSize(20); t.setTextColor(0xFFE8A058); t.setPadding(0, px(14), 0, px(4));
            ImageView i = new ImageView(this); i.setImageResource(Draw.res(this, "drawable", "pv_" + k.key)); i.setAdjustViewBounds(true); i.setContentDescription("إضافة " + k.name); i.setOnClickListener(new View.OnClickListener() { public void onClick(View x) { pin(k.key); } }); page.addView(i, new LinearLayout.LayoutParams(-1, -2));
        }
        if (Build.VERSION.SDK_INT >= 33 && checkSelfPermission("android.permission.POST_NOTIFICATIONS") != 0) requestPermissions(new String[] { "android.permission.POST_NOTIFICATIONS" }, 1);
        fill(); new Thread() { @Override public void run() { if (Store.old(Home.this)) Store.load(Home.this); done(null); } }.start();
    }
    @Override protected void onResume() { super.onResume(); fill(); }
    private void later() { page.postDelayed(new Runnable() { public void run() { fill(); } }, 500); }
    private void fill() {
        String n = Store.p(this).getString("city", null); place.setText(n == null ? "لم تُحدَّد المدينة بعد" : n + "   " + Store.word(this) + "   " + Store.deg(this, "temp", true)); play.setText(Music.on ? "إيقاف الموسيقى" : "تشغيل الموسيقى");
        int t = Store.p(this).getInt("track", 0); for (int i = 0; i < 4; i++) { songs[i].setText((i == t ? "● " : "") + (i < 3 ? Music.NAMES[i] : Store.p(this).getString("own", null) == null ? "اختر ملفاً صوتياً من التلفون" : Store.p(this).getString("ownName", "ملفي") + " (اضغط لتغييره)")); songs[i].setTextColor(i == t ? 0xFFFFD9A0 : 0xFFD8CBB4); }
    }
    private void done(final String say) { try { Draw.all(getApplicationContext()); } catch (Exception e) { android.util.Log.w("midnight", e); } runOnUiThread(new Runnable() { public void run() { fill(); if (say != null) Toast.makeText(Home.this, say, 1).show(); } }); }
    private void saveCity() {
        final String n = city.getText().toString().trim(); if (n.length() < 2) return;
        ((android.view.inputmethod.InputMethodManager) getSystemService(INPUT_METHOD_SERVICE)).hideSoftInputFromWindow(city.getWindowToken(), 0);
        new Thread() { @Override public void run() { String say; try { say = !Store.city(Home.this, n, null) ? "لم أجد هذه المدينة" : Store.load(Home.this) ? "تم" : "حُفظت المدينة، لكن تعذر جلب الطقس"; } catch (Exception e) { say = "لا يوجد اتصال"; } done(say); } }.start();
    }
    private void pick() { try { startActivityForResult(new Intent(Intent.ACTION_OPEN_DOCUMENT).addCategory(Intent.CATEGORY_OPENABLE).setType("audio/*").addFlags(Intent.FLAG_GRANT_READ_URI_PERMISSION | Intent.FLAG_GRANT_PERSISTABLE_URI_PERMISSION), 3); } catch (ActivityNotFoundException e) { Toast.makeText(this, "لا يوجد تطبيق ملفات", 1).show(); } }
    @Override protected void onActivityResult(int q, int ok, Intent d) {
        if (q != 3 || ok != RESULT_OK || d == null || d.getData() == null) return; Uri u = d.getData(); String n = "ملفي";
        try { getContentResolver().takePersistableUriPermission(u, Intent.FLAG_GRANT_READ_URI_PERMISSION); } catch (SecurityException e) { android.util.Log.w("midnight", e); }
        try { Cursor k = getContentResolver().query(u, null, null, null, null); if (k != null) { int i = k.getColumnIndex(OpenableColumns.DISPLAY_NAME); if (k.moveToFirst() && i >= 0 && k.getString(i) != null) n = k.getString(i).replaceAll("\\.[A-Za-z0-9]{2,4}$", ""); k.close(); } } catch (RuntimeException e) { android.util.Log.w("midnight", e); }
        Store.p(this).edit().putString("own", u.toString()).putString("ownName", n).putInt("track", 3).commit(); Music.send(this, "play"); later();
    }
    private void pin(String key) {
        if (Build.VERSION.SDK_INT >= 26) try { Object ok = AppWidgetManager.class.getMethod("requestPinAppWidget", ComponentName.class, Bundle.class, PendingIntent.class).invoke(AppWidgetManager.getInstance(this), new ComponentName(getPackageName(), getPackageName() + ".W_" + key), null, null); if (Boolean.TRUE.equals(ok)) return; } catch (Exception e) { android.util.Log.w("midnight", e); }
        Toast.makeText(this, "اضغط مطولاً على الشاشة الرئيسية، ثم الأدوات، ثم منتصف الليل", 1).show();
    }
    private void head(String t, int z) { TextView v = line(t); v.setTypeface(face); v.setTextSize(z); v.setTextColor(0xFFF6DDA8); v.setPadding(0, px(z > 30 ? 0 : 26), 0, px(6)); }
    private TextView line(String t) { TextView v = new TextView(this); v.setText(t); v.setTextSize(16); v.setTextColor(0xFFD8CBB4); page.addView(v); return v; }
    private LinearLayout row() { LinearLayout r = new LinearLayout(this); r.setGravity(Gravity.CENTER_VERTICAL); page.addView(r); return r; }
    private Button button(String t, View.OnClickListener l) { Button b = new Button(this); b.setText(t); b.setAllCaps(false); b.setTextSize(16); b.setTextColor(0xFFF3E6D0); GradientDrawable g = new GradientDrawable(); g.setColor(0xFF1C1820); g.setCornerRadius(px(14)); g.setStroke(px(1), 0xFF6A5038); b.setBackground(g); b.setPadding(px(18), 0, px(18), 0); b.setOnClickListener(l); LinearLayout.LayoutParams p = new LinearLayout.LayoutParams(-2, px(50)); p.setMargins(0, px(4), 0, px(4)); b.setLayoutParams(p); return b; }
    private void toggle(String t, final String key, boolean def) { Switch s = new Switch(this); s.setText(t); s.setTextSize(16); s.setTextColor(0xFFD8CBB4); s.setChecked(Store.p(this).getBoolean(key, def)); s.setPadding(0, px(12), 0, px(12)); s.setOnCheckedChangeListener(new CompoundButton.OnCheckedChangeListener() { public void onCheckedChanged(CompoundButton b, boolean on) { Store.p(Home.this).edit().putBoolean(key, on).commit(); new Thread() { @Override public void run() { done(null); } }.start(); } }); page.addView(s, new LinearLayout.LayoutParams(-1, -2)); }
}
