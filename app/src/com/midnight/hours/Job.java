package com.midnight.hours;
import android.app.*; import android.app.job.*; import android.content.*; import java.util.*;
/** Fresh weather about every 15 minutes, and a new date at midnight. */
public class Job extends JobService {
    @Override public boolean onStartJob(final JobParameters q) { new Thread() { @Override public void run() { boolean ok = Store.load(Job.this); try { Draw.all(Job.this); } catch (Exception e) { android.util.Log.w("midnight", e); } jobFinished(q, !ok && q.getJobId() == 2); } }.start(); return true; }
    @Override public boolean onStopJob(JobParameters q) { return false; }
    static void plan(Context c) {
        JobScheduler s = (JobScheduler) c.getSystemService(JOB_SCHEDULER_SERVICE); for (JobInfo i : s.getAllPendingJobs()) if (i.getId() == 1) return;
        s.schedule(new JobInfo.Builder(1, new ComponentName(c, Job.class)).setPeriodic(15 * 60000L).setRequiredNetworkType(JobInfo.NETWORK_TYPE_ANY).setPersisted(true).build());
    }
    static void now(Context c) { ((JobScheduler) c.getSystemService(JOB_SCHEDULER_SERVICE)).schedule(new JobInfo.Builder(2, new ComponentName(c, Job.class)).setRequiredNetworkType(JobInfo.NETWORK_TYPE_ANY).setOverrideDeadline(60000).build()); }
    static void midnight(Context c) { Calendar t = Calendar.getInstance(); t.add(Calendar.DATE, 1); t.set(Calendar.HOUR_OF_DAY, 0); t.set(Calendar.MINUTE, 0); t.set(Calendar.SECOND, 3); ((AlarmManager) c.getSystemService(ALARM_SERVICE)).set(AlarmManager.RTC, t.getTimeInMillis(), Draw.tap(c, 0, "date")); }
}
