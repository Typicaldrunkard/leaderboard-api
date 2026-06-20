
# Deploy to Render

1. Push this code to GitHub
2. Go to dashboard.render.com
3. New Web Service → Connect your repo
4. Render auto-detects the Dockerfile
5. Set environment: Runtime = Docker
6. Deploy

## Keep It Awake (Free Tier)

Render free web services sleep after 15 minutes of inactivity.

Use these ping services to keep it alive:

### Option A: UptimeRobot
- Sign up: uptimerobot.com
- Add New Monitor → HTTP(s)
- URL: https://YOUR-APP.onrender.com/
- Interval: 5 minutes
- Free plan works fine

### Option B: Cron-Job.org
- Sign up: cron-job.org
- Create job → URL: https://YOUR-APP.onrender.com/leaderboard
- Schedule: Every 10 minutes
- Completely free

## ⚠️ Warnings

1. Cold starts: ~30 seconds after sleep. Pinging prevents sleep but if Render restarts your service, first request is slow.
2. 750 hour limit: Enough for 1 app to run 24/7 for a month. If you deploy 2 apps, you will run out.
3. Unstable: Free tier can be restarted by Render at any time. You may lose in-memory data (our leaderboard store resets).

## Fix for Production

Add a free database so scores survive restarts:
- Render PostgreSQL: free tier included (suspends after 90 days inactivity)
- Or use Upstash Redis (free, no credit card)

For in-memory leaderboard testing, this is fine.
For real game launch, migrate to Railway ($5/mo) or paid Render ($7/mo).
