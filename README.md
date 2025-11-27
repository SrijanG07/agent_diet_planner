# AI Diet Planner 🥗🤖

An AI-powered diet planning application built with **Streamlit** and **Google Cloud Vertex AI (Gemini)**. This project was created during a Google Cloud Run workshop where I won a goodie for being the first to deploy! 🏆

## 🌟 Features

- **BMI Calculator**: Calculates BMI and provides category classification
- **AI-Powered Diet Plans**: Uses Google's Gemini model to generate personalized 7-day diet plans
- **User Input Customization**: 
  - Weight, Height, Age, Gender
  - Personal fitness goals
- **Clean UI**: Built with Streamlit for an intuitive user experience

## 🛠️ Technologies Used

- **Python 3.x**
- **Streamlit** - Web framework
- **Google Cloud Vertex AI** - Gemini generative AI model
- **Google Cloud Run** - Deployment platform

## 📋 Prerequisites

To run this locally, you'll need:

1. Python 3.8+
2. Google Cloud Platform account with:
   - Vertex AI API enabled
   - Service account with `roles/aiplatform.user` permissions
   - Project ID and location configured

## 🚀 Installation

1. Clone the repository:
```bash
git clone https://github.com/YOUR_USERNAME/agent_diet_planner.git
cd agent_diet_planner
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Set up Google Cloud credentials:
```bash
# Set environment variables
export GCP_PROJECT_ID="your-project-id"
export GCP_LOCATION="us-central1"

# Or create .streamlit/secrets.toml:
[gcp]
project_id = "your-project-id"
location = "us-central1"
```

4. Run the application:
```bash
streamlit run app.py
```

## 📁 Project Structure

```
agent_diet_planner/
├── app.py              # Main Streamlit application
├── vertex_client.py    # Vertex AI integration
├── bmi_calc.py         # BMI calculation utilities
├── requirements.txt    # Python dependencies
└── README.md          # This file
```

## 💡 How It Works

1. User enters their physical details (weight, height, age, gender)
2. User specifies fitness goals (e.g., "lose 5 kg", "gain muscle")
3. App calculates BMI instantly
4. Click "Generate AI Diet Plan" to call Vertex AI Gemini
5. AI generates a personalized 7-day meal plan with:
   - Daily calorie targets
   - Macronutrient breakdown
   - Breakfast, Lunch, Dinner, and snacks
   - Hydration guidance
   - Substitution options

## 🔑 Environment Variables

- `GCP_PROJECT_ID`: Your Google Cloud project ID
- `GCP_LOCATION`: GCP region (default: us-central1)

## 📝 Note on Running Locally

⚠️ **Important**: This app requires Google Cloud Vertex AI credentials to work. Without proper GCP setup:
- The BMI calculator will work
- AI diet plan generation will fail

To run fully functional:
1. You need a GCP account with billing enabled
2. Vertex AI API must be enabled
3. Valid service account credentials

This was originally deployed on **Google Cloud Run** during a workshop with provided credits.

## 🏆 Workshop Achievement

Created and deployed during a Google Cloud Run workshop where I won a goodie for being first to successfully deploy! 🎉

## 📄 License

This project was created for educational purposes during a Google Cloud workshop.

## 🙏 Acknowledgments

- Google Cloud Platform for providing workshop credits
- Workshop organizers for the learning opportunity
- Vertex AI Gemini for the AI capabilities

---

**Note**: The $5 workshop credits have been used. To run this project, you'll need your own GCP credentials and billing account.
