NovaShop - Complete Project (Phases 01–05)

cd novashop
python -m venv .venv
# Windows: .venv\Scripts\activate
# Linux/macOS: source .venv/bin/activate
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
# Optional demo data (fresh database only):
python manage.py loaddata sample_data
python manage.py runserver

Admin: http://127.0.0.1:8000/admin/
Home: http://127.0.0.1:8000/
Products: http://127.0.0.1:8000/products/
Register: http://127.0.0.1:8000/accounts/register/
Login: http://127.0.0.1:8000/accounts/login/
Profile: http://127.0.0.1:8000/accounts/profile/
Cart: http://127.0.0.1:8000/cart/

فاز پنجم به صورت پیشنهادی: سبد خرید مبتنی بر Session، بدون ثبت سفارش یا پرداخت. ورود برای استفاده از سبد الزامی نیست. سبد خرید موجودی انبار را رزرو یا کم نمی‌کند. خروج از حساب، Session و سبد را پاک می‌کند.

داده آزمایشی شامل ۴ دسته و ۱۲ محصول است. تصاویر نمونه هستند. فایل دیتابیس به‌صورت محلی با migrate ساخته می‌شود.
تنظیمات فقط برای محیط آموزشی و توسعه محلی است.
