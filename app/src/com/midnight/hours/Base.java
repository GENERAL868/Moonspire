package com.midnight.hours;
import android.appwidget.*; import android.content.*; import android.os.Bundle;
/** One home screen widget: each design has its own subclass, so that each has its own place in the picker. */
public abstract class Base extends AppWidgetProvider {
    final String first;
    Base(String first) { this.first = first; }
    @Override public void onUpdate(Context c, AppWidgetManager m, int[] ids) {
        for (int id : ids) { if (Store.p(c).getString("d" + id, null) == null) Store.p(c).edit().putString("d" + id, first).apply(); Draw.show(c, m, id); }
        Job.plan(c); Job.midnight(c); if (Store.old(c)) Job.now(c);
    }
    @Override public void onAppWidgetOptionsChanged(Context c, AppWidgetManager m, int id, Bundle b) { Draw.show(c, m, id); }
    @Override public void onDeleted(Context c, int[] ids) { for (int id : ids) Store.p(c).edit().remove("d" + id).apply(); }
}
