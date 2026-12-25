package app.lastlantern;
import android.app.Application; import android.content.Context; import java.io.*;
/** Keeps a note of a crash, so that the person can send it. */
public class App extends Application {
    @Override public void onCreate() {
        super.onCreate(); final Context c = this; final Thread.UncaughtExceptionHandler old = Thread.getDefaultUncaughtExceptionHandler();
        Thread.setDefaultUncaughtExceptionHandler(new Thread.UncaughtExceptionHandler() { @Override public void uncaughtException(Thread t, Throwable e) { note(c, e); if (old != null) old.uncaughtException(t, e); } });
    }
    static void note(Context c, Throwable e) {
        android.util.Log.w("lantern", e);
        try { StringWriter w = new StringWriter(); e.printStackTrace(new PrintWriter(w)); String s = w.toString(); Store.p(c).edit().putString("crash", new java.util.Date() + "\nAndroid " + android.os.Build.VERSION.RELEASE + " " + android.os.Build.MODEL + "\n" + s.substring(0, Math.min(3500, s.length()))).commit(); } catch (RuntimeException x) { }
    }
    @Override public void onTrimMemory(int level) { super.onTrimMemory(level); if (level >= TRIM_MEMORY_MODERATE) Pen.forget(); }
}
