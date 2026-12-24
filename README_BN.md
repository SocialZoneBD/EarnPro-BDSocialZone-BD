# EarnPro BDSocialZone BD — Django Project

## চালানোর নিয়ম
1. Python 3.11+ ইনস্টল করুন।
2. প্রজেক্ট ফোল্ডারে টার্মিনাল খুলুন।
3. `python -m venv .venv`
4. Windows: `.venv\Scripts\activate` | Termux/Linux: `source .venv/bin/activate`
5. `pip install -r requirements.txt`
6. `python manage.py makemigrations`
7. `python manage.py migrate`
8. `python manage.py createsuperuser`
9. `python manage.py runserver`

সাইট: http://127.0.0.1:8000/
অ্যাডমিন: http://127.0.0.1:8000/admin/

## আছে
- Member registration/login/dashboard
- Job types: Facebook, Instagram, Gmail-related, Math, Quiz, Typing, Micro Job, Sponsored content
- Job submission with optional screenshot; admin approval credits reward
- Wallet ledger and withdrawal request
- Leaderboard
- Digital service listing admin
- Admin actions to approve/reject submissions and mark withdrawals paid

## সীমাবদ্ধতা ও নিরাপত্তা
এটি কার্যকর starter implementation, production-ready earning/payment service নয়। কোনো Facebook/Instagram/Google account credentials, password, OTP বা recovery code সংগ্রহ করবেন না; account trading/transfer workflows এখানে অন্তর্ভুক্ত নয়। Social task অবশ্যই platform rules মেনে বৈধ কাজ হতে হবে। Ads-এর ক্ষেত্রে fake views/clicks বা ad-network manipulation করবেন না।
bKash/Nagad/USDT gateway integration, deposit workflow, withdrawal balance reservation/atomic processing, anti-fraud, email verification, rate limiting, audit logs, production database, HTTPS, backups ও deployment এখনও যুক্ত করতে হবে।
প্রোডাকশনে SECRET_KEY বদলান, DEBUG=False করুন, ALLOWED_HOSTS ও secure cookies/HTTPS সেট করুন।
