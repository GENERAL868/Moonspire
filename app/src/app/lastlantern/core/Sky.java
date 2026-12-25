package app.lastlantern.core;
import java.util.*;
/** Reads the forecast. Times come as seconds, so that no text of a date is taken apart. */
public final class Sky {
    public static final int SUN = 0, PART = 1, CLOUD = 2, RAIN = 3, STORM = 4, SNOW = 5, FOG = 6, MOON = 7;
    static final String[] WIN = { "sun", "part", "cloud", "rain", "storm", "snow", "fog", "moon" };
    public static String window(int k) { return "win_" + WIN[k]; }
    public static String url(double lat, double lon) { return "https://api.open-meteo.com/v1/forecast?latitude=" + String.format(Locale.US, "%.4f", lat) + "&longitude=" + String.format(Locale.US, "%.4f", lon) + "&current=temperature_2m,weather_code,is_day&hourly=temperature_2m,weather_code,is_day&daily=weather_code,temperature_2m_max,temperature_2m_min&timeformat=unixtime&timezone=auto&forecast_days=8"; }
    public static int kind(int c, boolean day) { return c <= 1 ? day ? SUN : MOON : c == 2 ? day ? PART : CLOUD : c == 3 ? CLOUD : c <= 48 ? FOG : c <= 67 ? RAIN : c <= 77 ? SNOW : c <= 82 ? RAIN : c <= 86 ? SNOW : STORM; }
    public static String word(int c) { return c <= 1 ? "صحو" : c == 2 ? "غيوم متفرقة" : c == 3 ? "غيوم" : c <= 48 ? "ضباب" : c <= 57 ? "رذاذ" : c <= 67 ? "مطر" : c <= 77 ? "ثلج" : c <= 82 ? "زخات مطر" : c <= 86 ? "زخات ثلج" : "عاصفة رعدية"; }
    static int deg(double c, boolean f) { return (int) Math.round(f ? c * 1.8 + 32 : c); }
    static final String[] DAY = { "الأحد", "الاثنين", "الثلاثاء", "الأربعاء", "الخميس", "الجمعة", "السبت" };
    public static String dayName(Calendar c) { return DAY[c.get(Calendar.DAY_OF_WEEK) - 1]; }
    static double num(Object list, int i) { Object v = ((List<?>) list).get(i); if (!(v instanceof Double)) throw new IllegalArgumentException("no value"); return (Double) v; }
    /** Fills in the weather. now is in milliseconds. Throws if the text is no forecast. */
    public static void read(String json, M m, long now, boolean f, boolean h24) {
        Map<?, ?> d = (Map<?, ?>) Json.read(json), h = (Map<?, ?>) d.get("hourly"), q = (Map<?, ?>) d.get("daily"), c = (Map<?, ?>) d.get("current"); TimeZone z = TimeZone.getTimeZone(String.valueOf(d.get("timezone"))); Calendar k = Calendar.getInstance(z); long s = now / 1000;
        List<?> at = (List<?>) h.get("time"); int n = 0; while (n + 1 < at.size() && num(at, n + 1) <= s) n++;
        // the measure of the hour, or, once that is old, the forecast for this hour
        boolean fresh = Math.abs(s - (Double) c.get("time")) < 5400; int code = (int) (fresh ? (Double) c.get("weather_code") : num(h.get("weather_code"), n)); boolean day = (fresh ? (Double) c.get("is_day") : num(h.get("is_day"), n)) > 0;
        m.temp = deg(fresh ? (Double) c.get("temperature_2m") : num(h.get("temperature_2m"), n), f); m.kind = kind(code, day); m.word = word(code); m.light = day; m.hours.clear(); m.next.clear();
        m.hours.add(new M.Hour("", m.kind, m.temp));
        for (int i = n + 1; i < at.size() && m.hours.size() < 8; i++) { k.setTimeInMillis((long) (num(at, i) * 1000)); int o = k.get(Calendar.HOUR_OF_DAY); m.hours.add(new M.Hour("" + (h24 ? o : o % 12 == 0 ? 12 : o % 12), kind((int) num(h.get("weather_code"), i), num(h.get("is_day"), i) > 0), deg(num(h.get("temperature_2m"), i), f))); }
        List<?> dt = (List<?>) q.get("time"); for (int i = 0; i < dt.size() && m.next.size() < 7; i++) { long t = (long) num(dt, i); if (t <= s) continue; k.setTimeInMillis((t + 43200) * 1000); m.next.add(new M.Day(dayName(k), "" + k.get(Calendar.DAY_OF_MONTH), kind((int) num(q.get("weather_code"), i), true), deg(num(q.get("temperature_2m_max"), i), f), deg(num(q.get("temperature_2m_min"), i), f))); }
        m.ready = true;
    }
}
