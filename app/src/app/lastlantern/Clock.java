package app.lastlantern;
import android.app.*; import android.app.job.*; import android.content.*; import android.net.Uri; import android.os.Build;
/** Keeps the time to the minute and the weather to a quarter of an hour. The alarm never wakes a sleeping phone. */
public class Clock extends JobService {
    static boolean exact(Context c) { if (Build.VERSION.SDK_INT < 31) return true; try { return (Boolean) AlarmManager.class.getMethod("canScheduleExactAlarms").invoke(c.getSystemService(ALARM_SERVICE)); } catch (Exception e) { return false; } }
    private static PendingIntent tick(Context c) { return PendingIntent.getBroadcast(c, 0, new Intent(c, Act.class).setAction("tick").setData(Uri.parse("lantern:tick")).addFlags(Intent.FLAG_RECEIVER_FOREGROUND), Show.FIX); }
    static void set(Context c) {
        AlarmManager a = (AlarmManager) c.getSystemService(ALARM_SERVICE); JobScheduler j = (JobScheduler) c.getSystemService(JOB_SCHEDULER_SERVICE); if (Show.list(c).isEmpty()) { a.cancel(tick(c)); j.cancel(1); return; }
        long t = (System.currentTimeMillis() / 60000 + 1) * 60000 + 40; if (exact(c)) try { a.setExact(AlarmManager.RTC, t, tick(c)); } catch (SecurityException e) { a.set(AlarmManager.RTC, t, tick(c)); } else a.set(AlarmManager.RTC, t, tick(c));
        for (JobInfo i : j.getAllPendingJobs()) if (i.getId() == 1) return; j.schedule(new JobInfo.Builder(1, new ComponentName(c, Clock.class)).setPeriodic(15 * 60000L).setRequiredNetworkType(JobInfo.NETWORK_TYPE_ANY).setPersisted(true).build());
    }
    /** Fetches the weather soon, but does not ask again within three minutes. */
    static void fetch(Context c) { long now = System.currentTimeMillis(); if (Math.abs(now - Store.p(c).getLong("asked", 0)) < 180000) return; Store.p(c).edit().putLong("asked", now).apply(); ((JobScheduler) c.getSystemService(JOB_SCHEDULER_SERVICE)).schedule(new JobInfo.Builder(2, new ComponentName(c, Clock.class)).setRequiredNetworkType(JobInfo.NETWORK_TYPE_ANY).setMinimumLatency(0).setOverrideDeadline(120000).build()); }
    @Override public boolean onStartJob(final JobParameters q) { final Context c = getApplicationContext(); new Thread() { @Override public void run() { try { if (Store.age(c) > 5 * 60000L && Store.load(c)) Show.all(c); Clock.set(c); } catch (RuntimeException e) { App.note(c, e); } jobFinished(q, false); } }.start(); return true; }
    @Override public boolean onStopJob(JobParameters q) { return false; }
}
