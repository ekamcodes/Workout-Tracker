# 🏋️ Exercise Tracker with Nutritionix & Sheety API

This Python script allows you to log your workouts using the **Nutritionix API** for exercise tracking and the **Sheety API** for storing them in a Google Sheet.

## 📌 Features
- **Natural Language Input**: Just type the exercise you did (e.g., *"Ran 5km"*, *"30 minutes cycling"*).
- **Automatic Data Fetching**: Retrieves exercise name, duration, and calories burned from the Nutritionix API.
- **Google Sheets Logging**: Stores your workout data (date, time, exercise, duration, calories) in a Google Sheet using Sheety API.

---

## 🚀 How It Works
1. User inputs the exercise description.
2. Script sends the query to **Nutritionix** to get workout details.
3. Script posts the results to your **Google Sheet** via **Sheety API**.

---

## 📦 Requirements
- Python 3.7+
- `requests` library
- `python-dotenv` library

Install dependencies:
```bash
pip install requests python-dotenv
```

---

## 🔑 Environment Variables
Create a `.env` file in the root directory with the following keys:

```env
APP_ID=your_nutritionix_app_id
API_KEY=your_nutritionix_api_key
SHEETY_AUTH=your_sheety_project_id
SHEETY_HEADER=Bearer your_sheety_auth_token
```

---

## ▶️ Usage
Run the script:
```bash
python main.py
```
When prompted:
```text
What exercise you did?
```
Type something like:
```
30 minutes cycling
```
Your workout will be automatically added to your Google Sheet.

---

## 📁 Example Output in Google Sheet
| Date       | Time     | Exercise   | Duration (min) | Calories |
|------------|----------|-----------|----------------|----------|
| 10/08/25   | 07:45:12 | Cycling    | 30             | 280      |
| 10/08/25   | 18:22:03 | Running    | 45             | 420      |

---

## 📜 License
This project is licensed under the MIT License – feel free to use, modify, and share.
