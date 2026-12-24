package com.midnight.hours;
import android.content.*; import org.json.*; import java.io.*; import java.net.*; import java.util.*;
/** What the person chose, and the weather. */
final class Store {
    static SharedPreferences p(Context c) { return c.getApplicationContext().getSharedPreferences("p", 0); }
    static boolean old(Context c) { return System.currentTimeMillis() - p(c).getLong("got", 0) > 12 * 60000L; }
    static String get(String u) throws IOException {
        HttpURLConnection h = (HttpURLConnection) new URL(u).openConnection(); h.setConnectTimeout(9000); h.setReadTimeout(9000); h.setRequestProperty("User-Agent", "MidnightHours/1.0 (Android)");
        try {
            if (h.getResponseCode() != 200) throw new IOException("HTTP " + h.getResponseCode());
            InputStream in = h.getInputStream(); ByteArrayOutputStream o = new ByteArrayOutputStream(); byte[] b = new byte[8192]; int n; while ((n = in.read(b)) > 0) o.write(b, 0, n); return o.toString("UTF-8");
        } finally { h.disconnect(); }
    }
    /** Finds a city by its name, in Arabic or in Latin letters. zone: prefer a place in that time zone. */
    static boolean city(Context c, String name, String zone) throws Exception {
        JSONArray a = new JSONObject(get("https://geocoding-api.open-meteo.com/v1/search?name=" + URLEncoder.encode(name, "UTF-8") + "&count=5&language=ar&format=json")).optJSONArray("results");
        if (a == null || a.length() == 0) return false;
        JSONObject best = a.getJSONObject(0);
        if (zone != null) for (int i = 0; i < a.length(); i++) if (zone.equals(a.getJSONObject(i).optString("timezone"))) { best = a.getJSONObject(i); break; }
        p(c).edit().putString("city", best.getString("name")).putString("lat", String.format(Locale.US, "%.3f", best.getDouble("latitude"))).putString("lon", String.format(Locale.US, "%.3f", best.getDouble("longitude"))).putBoolean("auto", zone != null).putLong("got", 0).remove("temp").commit();
        return true;
    }
    static synchronized boolean load(Context c) {
        try {
            if (p(c).getString("lat", null) == null) { String z = TimeZone.getDefault().getID(); if (!city(c, z.substring(z.lastIndexOf('/') + 1).replace('_', ' '), z)) return false; }
            String lat = p(c).getString("lat", "0"), lon = p(c).getString("lon", "0");
            JSONObject d = new JSONObject(get("https://api.open-meteo.com/v1/forecast?latitude=" + lat + "&longitude=" + lon + "&current=temperature_2m,weather_code&daily=temperature_2m_max,temperature_2m_min&forecast_days=1&timezone=auto"));
            JSONObject n = d.getJSONObject("current"), day = d.getJSONObject("daily");
            if (!lat.equals(p(c).getString("lat", "0"))) return false;   // the city was changed meanwhile
            p(c).edit().putFloat("temp", (float) n.getDouble("temperature_2m")).putInt("code", n.getInt("weather_code")).putFloat("hi", (float) day.getJSONArray("temperature_2m_max").getDouble(0)).putFloat("lo", (float) day.getJSONArray("temperature_2m_min").getDouble(0)).putLong("got", System.currentTimeMillis()).commit();
            return true;
        } catch (Exception e) { return false; }
    }
    static String deg(Context c, String key, boolean unit) {
        if (!p(c).contains(key)) return "—";
        boolean f = p(c).getBoolean("f", false); float t = p(c).getFloat(key, 0); return "\u2066" + Math.round(f ? t * 1.8f + 32 : t) + "°" + (unit ? f ? "F" : "C" : "") + "\u2069";
    }
    static String word(Context c) {
        if (!p(c).contains("temp")) return "بانتظار الطقس";
        long late = System.currentTimeMillis() - p(c).getLong("got", 0); if (late > 3 * 3600000L) return "قبل " + late / 3600000L + " ساعات";   // never show old weather as if it were new
        int k = p(c).getInt("code", 0);
        return k <= 1 ? "صحو" : k == 2 ? "غيوم متفرقة" : k == 3 ? "غائم" : k <= 48 ? "ضباب" : k <= 57 ? "رذاذ" : k <= 67 ? "مطر" : k <= 77 ? "ثلج" : k <= 82 ? "زخات مطر" : k <= 86 ? "زخات ثلج" : "عاصفة رعدية";
    }
}
