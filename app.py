import os
import streamlit as st
from bmi_calc import bmi, bmi_category
from vertex_client import generate_diet_plan

# Optional: show the uploaded screenshot inside the app (local path provided)
# Developer note: this is the uploaded file path; your environment will convert it to a served URL.
UPLOADED_IMAGE_PATH = "/mnt/data/c988bcfb-41d9-49f8-beb8-a4e797633299.png"

st.set_page_config(layout="wide", page_title="AI Diet Planner")

st.title("AI Diet Planner — Gemini (AI only)")

with st.sidebar:
    st.header("User Inputs")
    weight = st.number_input("Weight (kg)", 20.0, 300.0, 70.0, step=0.5, key="weight")
    height = st.number_input("Height (cm)", 100.0, 250.0, 170.0, step=0.5, key="height")
    age = st.number_input("Age", 5, 120, 25, key="age")
    gender = st.selectbox("Gender", ["male", "female", "other"], index=0, key="gender")
    goals = st.text_input("Goals (optional, e.g. lose 5 kg, gain muscle)", value="Maintain weight", key="goals")
    user_id = st.text_input("User ID (optional)", value="local_user", key="user_id")

# show reference image (optional)
try:
    st.sidebar.image(UPLOADED_IMAGE_PATH, caption="Reference image", use_column_width=True)
except Exception:
    # ignore if not found / not accessible
    pass

col1, col2 = st.columns([1, 2])
with col1:
    st.markdown("### Quick BMI")
    b = bmi(weight, height)
    st.metric("BMI", f"{b:.2f}")
    st.write("Category:", bmi_category(b))

with col2:
    if st.button("Generate AI Diet Plan"):
        params = {
            "weight": weight,
            "height": height,
            "age": age,
            "gender": gender,
            "goals": goals
        }
        # show spinner while generating
        with st.spinner("Generating diet plan with Gemini..."):
            try:
                plan = generate_diet_plan(params)
            except Exception as e:
                st.error(f"Failed to generate plan: {e}")
                plan = None

        if plan:
            st.success("Diet plan generated")
            st.subheader("Generated 7-day Diet Plan")
            st.write(plan)
        else:
            st.error("No plan generated. Check Vertex AI permissions and that your service account is configured.")
    else:
        st.info("Click 'Generate AI Diet Plan' to call Vertex AI (Gemini).")

# footer
st.markdown("---")
st.caption("Note: This demo uses Vertex AI Gemini. Ensure the service account or Cloud Run service has roles/aiplatform.user and Vertex AI API enabled.")
