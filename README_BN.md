# CRP Order — Backend foundation (not yet deployed)

এটি production backend-এর source foundation; live server বা Android APK নয়। PostgreSQL, secrets, hosting ও deployment credentials ছাড়া এটি public/live করা যাবে না।

## Run locally
1. Python 3.11+ এবং PostgreSQL 15+ ইনস্টল করুন।
2. `python -m venv .venv && source .venv/bin/activate`
3. `pip install -r requirements.txt`
4. `.env.example` কপি করে `.env` করুন; `DATABASE_URL` ও `JWT_SECRET` বদলান।
5. `psql "$DATABASE_URL" -f schema.sql`
6. `uvicorn app.main:app --reload`

API docs: `http://127.0.0.1:8000/docs`

## Important
- প্রথম Admin bootstrap, data import, Android client, responsive web admin/depot UI, invoice PDF, audit coverage, integration/security tests এবং hosting deployment এখনো বাকি।
- Default/shared password production-এ ব্যবহার করবেন না।
- Customer source-এর 2,364 code-missing row আলাদা exception CSV-তে আছে; স্বয়ংক্রিয়ভাবে import করা হয়নি।
