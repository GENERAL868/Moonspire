package app.lastlantern;
import android.content.*; import android.os.BatteryManager; import app.lastlantern.core.*; import java.io.*; import java.net.*; import java.util.*;
/** What the person chose, the weather, and all of it put together for a design. */
final class Store {
    static final String[] AR = { "ruqaa", "amiri", "messiri", "rakkas" }, AR_NAME = { "رقعة", "أميري", "المسيري", "رقّاص" }, NUM = { "bodoni", "cinzel", "fell" }, NUM_NAME = { "بودوني", "لاتيني قديم", "مطبعي عتيق" };
    static final String[] MONTH = { "يناير", "فبراير", "مارس", "أبريل", "مايو", "يونيو", "يوليو", "أغسطس", "سبتمبر", "أكتوبر", "نوفمبر", "ديسمبر" };
    static SharedPreferences p(Context c) { return c.getApplicationContext().getSharedPreferences("p", 0); }
    static boolean placed(Context c) { return p(c).contains("lat"); }
    static long age(Context c) { return System.currentTimeMillis() - p(c).getLong("got", 0); }
    static boolean h24(Context c) { int k = p(c).getInt("h24", 0); return k == 0 ? android.text.format.DateFormat.is24HourFormat(c) : k == 2; }
    static String title(Context c, int t) { return t < 5 ? M.TRACKS[t] : p(c).getString("ownName", "ملفي"); }
    static int track(Context c) { int t = p(c).getInt("track", 0); return t == 5 && !p(c).contains("own") ? 0 : t; }
    static String design(Context c, int id, String first) { return p(c).getString("d" + id, first); }
    static String get(String u) throws IOException {
        HttpURLConnection h = (HttpURLConnection) new URL(u).openConnection(); h.setConnectTimeout(8000); h.setReadTimeout(8000); h.setRequestProperty("User-Agent", "LastLantern/2.0 (Android)");
        try { if (h.getResponseCode() != 200) throw new IOException("HTTP " + h.getResponseCode()); InputStream in = h.getInputStream(); ByteArrayOutputStream o = new ByteArrayOutputStream(); byte[] b = new byte[8192]; int n; while ((n = in.read(b)) > 0) { o.write(b, 0, n); if (o.size() > 600000) throw new IOException("too long"); } return o.toString("UTF-8"); } finally { h.disconnect(); }
    }
    /** Cities by name, in Arabic or Latin letters: name, region, latitude, longitude. */
    static List<String[]> find(String name) throws IOException {
        List<String[]> r = new ArrayList<String[]>(); Object l = ((Map<?, ?>) Json.read(get("https://geocoding-api.open-meteo.com/v1/search?name=" + URLEncoder.encode(name.trim(), "UTF-8") + "&count=8&language=ar&format=json"))).get("results"); if (!(l instanceof List)) return r;
        for (Object o : (List<?>) l) { Map<?, ?> q = (Map<?, ?>) o; Object a = q.get("admin1"), k = q.get("country"); r.add(new String[] { String.valueOf(q.get("name")), (a == null ? "" : a + "، ") + (k == null ? "" : k), String.valueOf(q.get("latitude")), String.valueOf(q.get("longitude")) }); } return r;
    }
    static void place(Context c, String name, double lat, double lon) { p(c).edit().putString("city", name).putString("lat", String.valueOf(lat)).putString("lon", String.valueOf(lon)).remove("sky").remove("got").commit(); }
    static synchronized boolean load(Context c) {
        SharedPreferences s = p(c); String lat = s.getString("lat", null), lon = s.getString("lon", null); if (lat == null || lon == null) return false;
        try { String j = get(Sky.url(Double.parseDouble(lat), Double.parseDouble(lon))); Sky.read(j, new M(), System.currentTimeMillis(), false, true); if (!lat.equals(s.getString("lat", null)) || !lon.equals(s.getString("lon", null))) return false; s.edit().putString("sky", j).putLong("got", System.currentTimeMillis()).commit(); return true; }
        catch (IOException e) { return false; } catch (RuntimeException e) { android.util.Log.w("lantern", e); return false; }   // the last good weather stays
    }
    static M model(Context c, int id) {
        SharedPreferences s = p(c); M m = new M(); Calendar k = Calendar.getInstance(); boolean h24 = h24(c); m.hour = k.get(Calendar.HOUR_OF_DAY); m.minute = k.get(Calendar.MINUTE); int h = h24 ? m.hour : m.hour % 12 == 0 ? 12 : m.hour % 12; m.time = h + ":" + (m.minute < 10 ? "0" : "") + m.minute;
        m.day = k.get(Calendar.DAY_OF_MONTH); m.days = k.getActualMaximum(Calendar.DAY_OF_MONTH); m.dayName = Sky.dayName(k); m.month = MONTH[k.get(Calendar.MONTH)]; m.year = "" + k.get(Calendar.YEAR); m.city = s.getString("city", "");
        String j = s.getString("sky", null); if (j != null && age(c) < 30 * 3600000L) try { Sky.read(j, m, System.currentTimeMillis(), s.getBoolean("f", false), h24); } catch (RuntimeException e) { m.ready = false; m.hours.clear(); m.next.clear(); } if (!m.ready && placed(c)) m.word = "wait"; m.light = m.ready && m.light && s.getBoolean("day", true);
        Intent b = c.getApplicationContext().registerReceiver(null, new IntentFilter(Intent.ACTION_BATTERY_CHANGED)); if (b != null) { int l = b.getIntExtra(BatteryManager.EXTRA_LEVEL, 100), all = b.getIntExtra(BatteryManager.EXTRA_SCALE, 100); m.battery = all > 0 ? Math.round(l * 100f / all) : 100; m.charging = b.getIntExtra(BatteryManager.EXTRA_PLUGGED, 0) != 0; }
        m.playing = Music.on; m.track = track(c); m.title = title(c, m.track); m.pos = Music.part(); m.open = m.playing ? 1 : 0; for (int i = 0; i < 4; i++) m.level[i] = s.getInt("l" + i, i == 0 ? 2 : 0);
        m.mood = s.getInt("m" + id, s.getInt("mood", 0)); m.indic = s.getBoolean("indic", false); m.ar = AR[Math.min(3, s.getInt("ar", 0))]; m.num = NUM[Math.min(2, s.getInt("num", 0))]; int mv = s.getInt("move", 0); m.moving = mv == 0 || (mv == 1 && Music.on); return m;
    }
}
