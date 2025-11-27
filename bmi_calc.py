def bmi(weight_kg: float, height_cm: float) -> float:
    h_m = height_cm / 100.0
    return weight_kg / (h_m * h_m)

def bmi_category(bmi_value: float) -> str:
    if bmi_value < 18.5:
        return "Underweight"
    elif bmi_value < 25:
        return "Normal weight"
    elif bmi_value < 30:
        return "Overweight"
    else:
        return "Obese"

def simple_plan(bmi_value: float) -> str:
    cat = bmi_category(bmi_value)
    if cat == "Underweight":
        return "Increase calories with protein and healthy fats."
    elif cat == "Normal weight":
        return "Maintain balanced diet + regular exercise."
    elif cat == "Overweight":
        return "Mild calorie deficit + more activity."
    else:
        return "Consult a professional + controlled diet plan."
