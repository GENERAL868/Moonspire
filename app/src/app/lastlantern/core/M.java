package app.lastlantern.core;
import java.util.ArrayList;
/** All that a design may show, ready to draw. */
public final class M {
    public static final String[] TRACKS = { "أول الضباب", "ما قاله المطر", "غربان الأسلاك", "أجنحة بلا ريح", "آخر ساعة قبل الفجر" };
    public static final String[] WATCHES = { "الغروب", "الضباب", "المنتصف", "السَّحَر" }; public static final int[] WATCH = { 3, 0, 2, 4 };
    public static final String[] LAYERS = { "مطر", "ريح", "نار", "أجراس" };
    public static final class Hour { public String at; public int kind, t; public Hour(String a, int k, int t) { at = a; kind = k; this.t = t; } }
    public static final class Day { public String name, date; public int kind, hi, lo; public Day(String n, String d, int k, int h, int l) { name = n; date = d; kind = k; hi = h; lo = l; } }
    // the clock
    public int hour, minute, day, days; public String time, dayName, month, year;
    // the weather; ready is false until there is any
    public boolean ready, light; public int temp, kind; public String word = "", city = ""; public ArrayList<Hour> hours = new ArrayList<Hour>(); public ArrayList<Day> next = new ArrayList<Day>();
    // the phone
    public int battery = 100; public boolean charging;
    // the music
    public boolean playing; public int track; public String title = TRACKS[0]; public float pos, open; public int[] level = { 0, 0, 0, 0 };
    // the look
    public int mood; public boolean indic, moving; public String ar = "ruqaa", num = "bodoni";
    /** 0 to 1 while a tap's effect runs, else -1. */
    public float fx = -1;
    // what the design leaves for the launcher: places to tap, and moving pictures
    public static final class Spot { public String what, say; public float x, y, w, h; Spot(String q, String s, float x, float y, float w, float h) { what = q; say = s; this.x = x; this.y = y; this.w = w; this.h = h; } }
    public ArrayList<Spot> taps = new ArrayList<Spot>(), moves = new ArrayList<Spot>();
    public void tap(String what, String say, float x, float y, float w, float h) { taps.add(new Spot(what, say, x, y, w, h)); }
    public String date() { return dayName + " " + day + " " + month; }
    public String sky() { return ready ? temp + "° " + word : word.equals("wait") ? "بانتظار الطقس" : "اختر مدينتك"; }
}
