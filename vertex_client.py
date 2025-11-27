import os
import streamlit as st
import vertexai
from vertexai.preview.generative_models import GenerativeModel

# Initialize Vertex AI
def init_vertex(project_id: str = None, location: str = None):
    # Prefer environment variables; fallback to secrets.toml
    if project_id is None:
        project_id = (
            os.environ.get("GCP_PROJECT_ID")
            or (st.secrets["gcp"]["project_id"] if "gcp" in st.secrets else None)
        )
    if location is None:
        location = (
            os.environ.get("GCP_LOCATION")
            or (st.secrets["gcp"]["location"] if "gcp" in st.secrets else "us-central1")
        )
    vertexai.init(project=project_id, location=location)

def _build_prompt(params: dict) -> str:
    return f"""
You are a certified nutritionist. Create a clear, practical, and personalized 7-day diet plan.

User details:
- Gender: {params.get('gender')}
- Age: {params.get('age')}
- Weight (kg): {params.get('weight')}
- Height (cm): {params.get('height')}
- Goals: {params.get('goals', 'Maintain weight')}

Requirements:
1. Provide daily calorie target + reason.
2. Include macronutrient breakdown.
3. List Breakfast/Lunch/Dinner + 1-2 snacks for all 7 days.
4. Add hydration guidance and substitution options.
5. Keep it culturally adaptable.

Return the plan in clean, readable plain text.
"""

def generate_diet_plan(params: dict, project_id: str = None, location: str = None, model_name: str = "gemini-2.5-pro") -> str:
    init_vertex(project_id=project_id, location=location)
    model = GenerativeModel(model_name)

    prompt = _build_prompt(params)
    response = model.generate_content(prompt)

    # Handle different SDK formats
    if hasattr(response, "text"):
        return response.text
    if isinstance(response, (list, tuple)) and len(response) > 0:
        return str(response[0])
    return str(response)
