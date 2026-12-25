package app.lastlantern;
import android.appwidget.*; import android.content.*; import android.os.Bundle;
/** One widget of the picker. Each design has its own subclass. */
public abstract class Base extends AppWidgetProvider {
    final String first; Base(String first) { this.first = first; }
    private void later(final Context c, final int[] ids) { final PendingResult r = goAsync(); new Thread() { @Override public void run() { try { for (int id : ids) Show.one(c, id, Store.design(c, id, first)); Clock.set(c); if (Store.placed(c) && Store.age(c) > 14 * 60000L) Clock.fetch(c); } catch (RuntimeException e) { App.note(c, e); } finally { r.finish(); } } }.start(); }
    @Override public void onUpdate(Context c, AppWidgetManager m, int[] ids) { later(c, ids); }
    @Override public void onAppWidgetOptionsChanged(Context c, AppWidgetManager m, int id, Bundle b) { later(c, new int[] { id }); }
    @Override public void onDeleted(Context c, int[] ids) { SharedPreferences.Editor e = Store.p(c).edit(); for (int id : ids) e.remove("d" + id).remove("m" + id); e.apply(); }
    @Override public void onRestored(Context c, int[] a, int[] b) { SharedPreferences s = Store.p(c); SharedPreferences.Editor e = s.edit(); for (int i = 0; i < a.length; i++) { if (s.contains("d" + a[i])) e.putString("d" + b[i], s.getString("d" + a[i], first)); if (s.contains("m" + a[i])) e.putInt("m" + b[i], s.getInt("m" + a[i], 0)); } e.apply(); }
}
