```markdown
# 🚗 Used Car Price Prediction / پیش‌بینی قیمت خودروهای کارکرده

## 📖 English
This project predicts the price of used cars based on features like **year**, **mileage**, **transmission type**, and **color**. It uses a **Linear Regression** model from Scikit-learn and handles categorical variables with **One-Hot Encoding**.

### 🔧 Requirements
```bash
pip install -r requirements.txt
```

🚀 How to Run

1. Put your CSV dataset file next to the code.
2. Update the filename in the code if needed.
3. Run the script:

```bash
python car_price_predictor.py
```

📊 Sample Output

```
MAE: 45,200,000 تومان
R²: 0.876
✅ Model saved.
💰 Predicted price: 620,000,000 تومان
```

---

📖 فارسی

این پروژه قیمت خودروهای کارکرده رو بر اساس ویژگی‌هایی مثل سال تولید، کارکرد، نوع گیربکس و رنگ پیش‌بینی می‌کنه. مدل از رگرسیون خطی استفاده می‌کنه و داده‌های غیرعددی رو با One-Hot Encoding تبدیل می‌کنه.

🔧 کتابخانه‌های مورد نیاز

```bash
pip install -r requirements.txt
```

🚀 نحوه اجرا

۱. فایل CSV دیتاست رو کنار کد بذارید.
۲. در صورت نیاز، اسم فایل رو توی کد تغییر بدید.
۳. کد رو اجرا کنید:

```bash
python car_price_predictor.py
```

📊 خروجی نمونه

```
MAE: 45,200,000 تومان
R²: 0.876
✅ مدل ذخیره شد.
💰 قیمت پیش‌بینی شده: 620,000,000 تومان
```

---

📁 Project Structure / ساختار پروژه

```
car-price-prediction/
│
├── car_price_predictor.py   # Main code / کد اصلی
├── requirements.txt          # Dependencies / کتابخانه‌ها
├── README.md                # This file / این فایل
└── car_data.csv             # Dataset (optional) / دیتاست (اختیاری)
```

---

👨‍💻 Developer / توسعه‌دهنده

[Abolfazl] - abolfazsheibani

---

⭐ If you like it, give it a star! / اگر خوشتون اومد، ستاره بدید!

```
