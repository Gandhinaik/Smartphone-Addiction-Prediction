
import streamlit as st
import pandas as pd
import joblib
import re

# ==========================================================
# 1. PAGE CONFIGURATION
# ==========================================================

st.set_page_config(
    page_title="Smartphone Addiction Predictor",
    page_icon="📱",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==========================================================
# 2. LOAD MODEL AND FEATURES
# ==========================================================

@st.cache_resource
def load_model():
    model = joblib.load("smartphone_addiction_model.pkl")
    features = joblib.load("feature_names.pkl")
    return model, features


try:
    model, feature_names = load_model()

except Exception as e:
    st.error(f"Unable to load model files: {e}")
    st.stop()


# ==========================================================
# 3. CUSTOM CSS
# ==========================================================

st.markdown("""
<style>

.stApp {
    background-color: #F5F7FB;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1250px;
}

div[data-testid="stMetric"] {
    background-color: white;
    padding: 18px;
    border-radius: 14px;
    border: 1px solid #E5E7EB;
}

div[data-testid="stForm"] {
    background-color: white;
    padding: 22px;
    border-radius: 16px;
    border: 1px solid #E5E7EB;
}

.stButton > button,
.stFormSubmitButton > button {
    background-color: #2563EB;
    color: white;
    border-radius: 10px;
    border: none;
    padding: 12px;
    font-weight: 650;
    width: 100%;
}

section[data-testid="stSidebar"] {
    background-color: #EFF6FF;
}

</style>
""", unsafe_allow_html=True)


# ==========================================================
# 4. SIDEBAR
# ==========================================================

with st.sidebar:

    st.title("📱 Digital Wellness")

    st.caption("AI-Powered Smartphone Usage Analysis")

    st.divider()

    st.subheader("🎯 About This Project")

    st.write(
        """
        This application uses a Random Forest
        Regression model to estimate smartphone
        addiction scores based on daily usage patterns.
        """
    )

    st.divider()

    st.subheader("📊 Features")

    st.markdown("""
    - Machine Learning prediction
    - Smartphone usage analytics
    - Personalized recommendations
    - Digital wellness checklist
    - Healthy lifestyle suggestions
    """)

    st.divider()

    st.subheader("🤖 Model Information")

    st.info("""
    Algorithm: Random Forest Regressor

    Output: Estimated score from 0 to 10

    Application: Digital Wellness Analysis
    """)

    st.caption("Educational project | Not a medical diagnosis")


# ==========================================================
# 5. MAIN TITLE
# ==========================================================

st.title("📱 Smartphone Addiction Predictor")

st.write(
    "Enter your daily smartphone usage details "
    "to estimate your smartphone usage score."
)

st.divider()


# ==========================================================
# 6. INPUT FORM
# ==========================================================

st.subheader("📝 Enter Your Usage Details")

st.caption("All values should represent your daily usage.")

with st.form("prediction_form"):

    col1, col2 = st.columns(2)

    with col1:

        st.markdown("### 📱 Screen Time Details")

        daily_usage = st.number_input(
            "Daily Usage Hours",
            min_value=0.0,
            max_value=24.0,
            value=None,
            step=0.5,
            placeholder="Enter daily usage hours"
        )

        social_media = st.number_input(
            "Social Media Hours",
            min_value=0.0,
            max_value=24.0,
            value=None,
            step=0.5,
            placeholder="Enter social media hours"
        )

        gaming = st.number_input(
            "Gaming Hours",
            min_value=0.0,
            max_value=24.0,
            value=None,
            step=0.5,
            placeholder="Enter gaming hours"
        )

    with col2:

        st.markdown("### ⚙️ Smartphone Activity")

        apps = st.number_input(
            "Apps Used Daily",
            min_value=0,
            max_value=100,
            value=None,
            step=1,
            placeholder="Enter number of apps"
        )

        phone_checks = st.number_input(
            "Phone Checks Per Day",
            min_value=0,
            max_value=1000,
            value=None,
            step=1,
            placeholder="Enter phone checks"
        )

        sleep = st.number_input(
            "Sleep Hours",
            min_value=0.0,
            max_value=24.0,
            value=None,
            step=0.5,
            placeholder="Enter sleep hours"
        )

    submitted = st.form_submit_button(
        "🔍 Predict Smartphone Usage Level",
        use_container_width=True
    )


# ==========================================================
# 7. FEATURE NAME MAPPING
# ==========================================================

def normalize_name(name):
    return re.sub(r"[^a-z0-9]", "", str(name).lower())


# User input values

input_values = {

    "daily_usage": daily_usage if 'daily_usage' in globals() else None,
    "social_media": social_media if 'social_media' in globals() else None,
    "gaming": gaming if 'gaming' in globals() else None,
    "apps": apps if 'apps' in globals() else None,
    "phone_checks": phone_checks if 'phone_checks' in globals() else None,
    "sleep": sleep if 'sleep' in globals() else None

}


# Different names used in training datasets

feature_aliases = {

    "daily_usage": [
        "dailyusagehours",
        "dailyusage",
        "screentime",
        "totalusagehours"
    ],

    "social_media": [
        "socialmediahours",
        "timeonsocialmedia",
        "socialmedia",
        "socialmediausage",
        "socialmediausagehours"
    ],

    "gaming": [
        "gaminghours",
        "timeongaming",
        "gaming",
        "gamingusagehours"
    ],

    "apps": [
        "appsuseddaily",
        "numberofappsused",
        "appsused",
        "numberofapps"
    ],

    "phone_checks": [
        "phonechecksperday",
        "phonechecks",
        "numberofphonechecks",
        "phonechecksdaily"
    ],

    "sleep": [
        "sleephours",
        "hoursofsleep",
        "dailysleephours",
        "sleepduration"
    ]

}


# Create a reverse mapping

normalized_aliases = {}

for input_key, aliases in feature_aliases.items():

    for alias in aliases:

        normalized_aliases[normalize_name(alias)] = input_key


# ==========================================================
# 8. PREDICTION AND VALIDATION
# ==========================================================

if submitted:

    values = [
        daily_usage,
        social_media,
        gaming,
        apps,
        phone_checks,
        sleep
    ]

    st.session_state.pop("prediction_result", None)

    if any(value is None for value in values):

        st.error("⚠️ Please fill in all the fields before predicting.")

    elif daily_usage <= 0:

        st.error("Daily Usage Hours must be greater than zero.")

    elif social_media + gaming > daily_usage:

        st.error(
            "Social Media Hours + Gaming Hours cannot exceed "
            "Daily Usage Hours."
        )

    elif sleep <= 0:

        st.warning("Please enter your actual sleep hours.")

    else:

        try:

            # Match the trained feature names

            final_values = {}

            missing_features = []

            for feature in feature_names:

                normalized_feature = normalize_name(feature)

                input_key = normalized_aliases.get(
                    normalized_feature
                )

                if input_key is None:

                    missing_features.append(feature)

                else:

                    final_values[feature] = input_values[input_key]


            if missing_features:

                st.error(
                    "The following model features do not have "
                    "matching input fields: "
                    + ", ".join(missing_features)
                )

                st.info(
                    "Check feature_names.pkl and your original "
                    "model training dataset. The application "
                    "must collect every feature used during training."
                )

            else:

                # Maintain exact training feature order

                input_data = pd.DataFrame(
                    [[final_values[f] for f in feature_names]],
                    columns=feature_names
                )

                # Model prediction

                prediction = float(
                    model.predict(input_data)[0]
                )

                prediction = max(0.0, min(10.0, prediction))

                # Save results

                st.session_state["prediction_result"] = {

                    "prediction": prediction,
                    "daily_usage": daily_usage,
                    "social_media": social_media,
                    "gaming": gaming,
                    "apps": apps,
                    "phone_checks": phone_checks,
                    "sleep": sleep

                }

                st.success("✅ Prediction completed successfully!")

        except Exception as e:

            st.error(f"Prediction error: {e}")


# ==========================================================
# 9. DISPLAY PREDICTION RESULTS
# ==========================================================

if "prediction_result" in st.session_state:

    result = st.session_state["prediction_result"]

    prediction = result["prediction"]

    daily_usage = result["daily_usage"]
    social_media = result["social_media"]
    gaming = result["gaming"]
    apps = result["apps"]
    phone_checks = result["phone_checks"]
    sleep = result["sleep"]

    # Category classification

    if prediction <= 3:

        category = "Low"
        color = "#16A34A"
        message = "🎉 Great job! Keep maintaining your healthy habits."

        description = (
            "Your estimated smartphone usage score is low. "
            "Continue maintaining a balanced digital routine."
        )

        action_title = "🌱 Maintain Your Healthy Habits"

    elif prediction <= 6:

        category = "Moderate"
        color = "#D97706"
        message = "💡 There is room for improvement!"

        description = (
            "Your estimated smartphone usage score is moderate. "
            "Consider reducing unnecessary screen time."
        )

        action_title = "💡 Small Changes Make a Big Difference"

    else:

        category = "High"
        color = "#DC2626"
        message = "❤️ Focus on building healthier digital habits!"

        description = (
            "Your estimated smartphone usage score is high. "
            "Consider setting app limits and taking regular breaks."
        )

        action_title = "❤️ Start Building Healthier Habits"


    # ======================================================
    # 10. RESULT METRICS
    # ======================================================

    st.divider()

    st.subheader("📊 Your Prediction Results")

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Prediction Score",
        f"{prediction:.2f} / 10"
    )

    col2.metric(
        "Estimated Category",
        category
    )

    col3.metric(
        "Daily Screen Time",
        f"{daily_usage:.1f} Hours"
    )


    # ======================================================
    # 11. RESULT MESSAGE
    # ======================================================

    st.subheader("Your Assessment")

    if category == "Low":

        st.success(message)

    elif category == "Moderate":

        st.warning(message)

    else:

        st.error(message)

    st.write(description)

    st.markdown(f"### Estimated Level: {category}")


    # ======================================================
    # 12. SCORE INDICATOR
    # ======================================================

    st.subheader("📈 Smartphone Usage Score")

    st.progress(int(prediction * 10))

    st.caption(f"Your estimated score is {prediction:.2f} out of 10.")

    st.caption("0–3: Low | Above 3–6: Moderate | Above 6–10: High")


    # ======================================================
    # 13. USAGE ANALYTICS
    # ======================================================

    st.divider()

    st.subheader("📈 Your Usage Analytics")

    tab1, tab2 = st.tabs([
        "📊 Activity Analysis",
        "💤 Sleep Analysis"
    ])

    with tab1:

        other_usage = max(
            0,
            daily_usage - social_media - gaming
        )

        chart_data = pd.DataFrame({

            "Activity": [
                "Social Media",
                "Gaming",
                "Other Usage"
            ],

            "Hours": [
                social_media,
                gaming,
                other_usage
            ]

        })

        st.bar_chart(
            chart_data.set_index("Activity"),
            color="#3B82F6"
        )

        col1, col2, col3 = st.columns(3)

        col1.metric("Social Media", f"{social_media:.1f} Hrs")

        col2.metric("Gaming", f"{gaming:.1f} Hrs")

        col3.metric("Other Usage", f"{other_usage:.1f} Hrs")


    with tab2:

        col1, col2 = st.columns(2)

        with col1:

            st.metric("Daily Sleep", f"{sleep:.1f} Hours")

            if sleep >= 7:

                st.success(
                    "Your sleep duration meets the general "
                    "adult recommendation."
                )

            else:

                st.warning(
                    "Your sleep duration is below the general "
                    "adult recommendation of 7 hours."
                )

        with col2:

            st.metric("Phone Checks", phone_checks)

            st.metric("Apps Used", apps)


    # ======================================================
    # 14. PERSONALIZED RECOMMENDATIONS
    # ======================================================

    st.divider()

    st.subheader("💡 Personalized Recommendations")

    st.markdown(f"### {action_title}")

    recommendations = []

    if category == "Low":

        recommendations.extend([
            "Continue maintaining your current screen-time routine.",
            "Spend quality time with family and friends.",
            "Continue taking regular breaks from smartphone usage."
        ])

    elif category == "Moderate":

        recommendations.extend([
            "Try reducing unnecessary daily screen time.",
            "Set daily limits for social media applications.",
            "Avoid checking your phone immediately after waking up.",
            "Take regular breaks during smartphone usage."
        ])

    else:

        recommendations.extend([
            "Start reducing unnecessary smartphone usage.",
            "Set app timers for social media and gaming.",
            "Keep your phone away during study and work sessions.",
            "Replace unnecessary phone usage with physical activities.",
            "Consider professional support if phone use disrupts daily life."
        ])

    if social_media > 3:

        recommendations.append(
            "Your social media usage is above 3 hours. "
            "Consider setting a daily app limit."
        )

    if gaming > 3:

        recommendations.append(
            "Your gaming time is above 3 hours. "
            "Try scheduling specific gaming periods."
        )

    if sleep < 7:

        recommendations.append(
            "Try maintaining a consistent sleep schedule "
            "and aim for at least 7 hours of sleep."
        )

    if daily_usage > 6:

        recommendations.append(
            "Consider gradually reducing your overall screen time."
        )

    recommendations = list(dict.fromkeys(recommendations))

    for i, recommendation in enumerate(recommendations, 1):

        st.markdown(f"**{i}.** {recommendation}")


    # ======================================================
    # 15. DIGITAL WELLNESS CHECKLIST
    # ======================================================

    st.divider()

    st.subheader("✅ Daily Digital Wellness Challenge")

    st.write(
        "Complete these healthy habits to build "
        "a better relationship with your smartphone."
    )

    habits = [
        "Limited unnecessary social media usage",
        "Avoided phone usage during meals",
        "Took regular breaks from screen time",
        "Spent time on physical activities",
        "Avoided smartphone usage before sleeping"
    ]

    completed = 0

    col1, col2 = st.columns(2)

    for i, habit in enumerate(habits):

        with col1 if i < 3 else col2:

            if st.checkbox(habit, key=f"wellness_{i}"):

                completed += 1

    progress = completed / len(habits)

    st.progress(progress)

    st.markdown(
        f"### 🏆 Your Daily Progress: {completed}/{len(habits)}"
    )

    if completed == 5:

        st.balloons()

        st.success(
            "Excellent! You completed all your digital wellness habits!"
        )

    elif completed >= 3:

        st.success(
            "Great progress! Keep building healthy habits."
        )

    else:

        st.info(
            "Every small step counts. Keep working towards a healthier routine!"
        )


    # ======================================================
    # 16. HEALTHY DIGITAL HABITS
    # ======================================================

    st.divider()

    st.subheader("🌟 Healthy Digital Habits")

    col1, col2, col3 = st.columns(3)

    with col1:

        st.info("""
        🌙 **Better Sleep**

        Avoid unnecessary smartphone usage before bedtime.
        Maintain a consistent sleeping routine.
        """)

    with col2:

        st.info("""
        🚶 **Stay Active**

        Spend time walking, exercising, reading,
        and participating in offline activities.
        """)

    with col3:

        st.info("""
        📵 **Take Breaks**

        Take regular breaks from your smartphone
        and focus on important daily activities.
        """)


    # ======================================================
    # 17. DISCLAIMER
    # ======================================================

    st.divider()

    st.warning("""
    **Disclaimer**

    This application provides estimated smartphone usage
    scores based on a Machine Learning model and its training
    dataset.

    Low, Moderate, and High categories are illustrative score
    ranges, not clinically validated diagnostic thresholds.

    This application is intended for educational and digital
    wellness awareness purposes only. It is not a medical diagnosis.
    """)


# ==========================================================
# 18. FOOTER
# ==========================================================

st.divider()

st.caption(
    "Smartphone Addiction Prediction System | "
    "Python | Streamlit | Pandas | Scikit-learn"
)

