
import os
import pandas as pd
from fuzzywuzzy import process

# ✅ Load food data safely (portable path)
BASE_DIR = os.path.dirname(__file__)
CSV_PATH = os.path.join(BASE_DIR, "data", "foods1.csv")

try:
    food_data = pd.read_csv(CSV_PATH)
except FileNotFoundError:
    print(f"❌ ERROR: foods1.csv not found at {CSV_PATH}")
    food_data = pd.DataFrame()  # empty to prevent crashes


def calculate_bmr(weight, height, age, gender):
    """Calculate Basal Metabolic Rate (BMR)"""
    try:
        if gender.lower() == "male":
            return 10 * weight + 6.25 * height - 5 * age + 5
        else:
            return 10 * weight + 6.25 * height - 5 * age - 161
    except Exception as e:
        print("❌ Error calculating BMR:", e)
        return 0


def calculate_tdee(bmr, activity_level):
    """Calculate Total Daily Energy Expenditure (TDEE)"""
    activity_factors = {
        "sedentary": 1.2,
        "light": 1.375,
        "moderate": 1.55,
        "active": 1.725
    }
    try:
        return bmr * activity_factors.get(activity_level.lower(), 1.2)
    except Exception as e:
        print("❌ Error calculating TDEE:", e)
        return 0


def get_food_nutrition(food_name):
    """Find nutrition info for a given food using fuzzy matching"""
    if food_data.empty:
        print("⚠️ food_data is empty — CSV may not have loaded.")
        return None

    try:
        # List of food choices
        choices = food_data["food"].astype(str).tolist()

        # Fuzzy match
        match, score = process.extractOne(food_name, choices)
        if score < 70:
            print(f"⚠️ Low match score ({score}) for '{food_name}'")
            return None

        # Get the matching row safely
        row = food_data.loc[food_data["food"] == match].iloc[0]

        return {
            "food": match,
            "calories": float(row["calories"]),
            "protein": float(row["protein"]),
            "fat": float(row["fat"]),
            "carbs": float(row["carbs"]),
            "sodium": float(row["sodium"]),
            "sugar": float(row["sugar"])
        }

    except Exception as e:
        print("❌ Error in get_food_nutrition:", e)
        return None


def evaluate_food(food_info, tdee, protein_target):
    """Check if this food fits user's diet"""
    if not food_info:
        return {"decision": "REJECT", "reason": "Food data not found."}

    result = "ACCEPT"
    reason = "This fits your daily goal."

    try:
        if food_info["calories"] > tdee * 0.6:
            result = "REJECT"
            reason = "Too high in calories."
        elif food_info["sodium"] > 700:
            result = "ADJUST"
            reason = "High sodium content."
    except Exception as e:
        print("❌ Error in evaluate_food:", e)
        result = "REJECT"
        reason = "Data processing error."

    return {"decision": result, "reason": reason}

