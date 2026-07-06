# -*- coding: utf-8 -*-
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.metrics import mean_absolute_error, r2_score
import joblib

# ============ ۱. خواندن دیتا ============
df = pd.read_csv('cars_clean.csv', encoding='utf-8')

# ============ ۲. تنظیم اسم ستون‌ها ============
df.columns = ['model', 'year', 'trim', 'mileage', 'transmission', 'color', 'price']

# ============ ۳. حذف ردیف اول اضافی ============
df = df.drop(0).reset_index(drop=True)

# ============ ۴. تمیزکاری (با تبدیل به string اول) ============
# اول مطمئن میشیم string هستن
df['mileage'] = df['mileage'].astype(str)
df['price'] = df['price'].astype(str)

# تمیز کردن کارکرد
df['mileage'] = df['mileage'].replace(['کارکرد صفر', 'کارکرده'], '0')
df['mileage'] = df['mileage'].str.replace(',', '').str.replace(' کیلومتر', '').astype(float)

# تمیز کردن قیمت
df['price'] = df['price'].str.replace(',', '').astype(float)

# ============ ۵. انتخاب ویژگی‌ها ============
X = df[['year', 'mileage', 'transmission', 'color']]
y = df['price']

# ============ ۶. تبدیل غیرعددی به عددی ============
preprocessor = ColumnTransformer([
    ('num', 'passthrough', ['year', 'mileage']),
    ('cat', OneHotEncoder(handle_unknown='ignore'), ['transmission', 'color'])
])

# ============ ۷. مدل ============
model = Pipeline([
    ('preprocessor', preprocessor),
    ('regressor', LinearRegression())
])

# ============ ۸. آموزش ============
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
model.fit(X_train, y_train)

# ============ ۹. ارزیابی ============
y_pred = model.predict(X_test)
print(f"MAE: {mean_absolute_error(y_test, y_pred):,.0f} تومان")
print(f"R²: {r2_score(y_test, y_pred):.3f}")

# ============ ۱۰. ذخیره ============
joblib.dump(model, 'car_price_model_full.pkl')
print("✅ مدل ذخیره شد.")

# ============ ۱۱. پیش‌بینی جدید ============
new_car = pd.DataFrame([[
    1401,
    30000,
    'دنده ای',
    'سفید'
]], columns=['year', 'mileage', 'transmission', 'color'])

print(f"💰 قیمت: {model.predict(new_car)[0]:,.0f} تومان")
