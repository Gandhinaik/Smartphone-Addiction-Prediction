
import streamlit as st
import pandas as pd
import joblib

# ==========================================================
# 1. PAGE CONFIGURATION
# ==========================================================

st.set_page_config(
    page_title="Digital Wellness | AI Predictor",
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

/* Main application */

.stApp {
    background-color: #F5F7FB;
}

/* Main content */

.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1250px;
}

/* Header */

.hero {
    background: linear-gradient(120deg, #172554, #2563EB);
    padding: 35px;
    border-radius: 18px;
    color: white;
    margin-bottom: 25px;
}

.hero h1 {
    color: white;
    font-size: 34px;
    font-weight: 800;
}

.hero p {
    color: #DBEAFE;
    font-size: 16px;
}

/* Section heading */

.section-title {
    font-size: 23px;
    font-weight: 750;
    color: #172554;
    margin-bottom: 5px;
}

/* Prediction card */

.result-card {
    padding: 25px;
    border-radius: 16px;
    margin-top: 15px;
    margin-bottom: 15px;
}

.result-card h2 {
    font-size: 25px;
    margin-bottom: 8px;
}

.result-card p {
    font-size: 16px;
    line-height: 1.7;
}

/* Metric cards */

div[data-testid="stMetric"] {
    background-color: white;
    padding: 18px;
    border-radius: 14px;
    border: 1px solid #E5E7EB;
    box-shadow: 0 2px 8px rgba(0,0,0,0.04);
}

/* Form container */

div[data-testid="stForm"] {
    background-color: white;
    padding: 22px;
    border-radius: 16px;
    border: 1px solid #E5E7EB;
}

/* Buttons */

.stButton > button,
.stFormSubmitButton > button {
    background: linear-gradient(90deg, #2563EB, #1D4ED8);
    color: white;
    border-radius: 10px;
    border: none;
    padding: 12px;
    font-weight: 650;
    width: 100%;
}

/* Sidebar */

section[data-testid="stSidebar"] {
    background-color: #EFF6FF;
}

/* Information cards */

.info-card {
    background: white;
    padding: 20px;
    border-radius: 14px;
    border: 1px solid #E5E7EB;
    height: 100%;
}

.footer {
    text-align: center;
    color: #64748B;
    padding: 20px;
    font-size: 13px;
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

    st.markdown("### 🎯 About This Project")

    st.write(
        """
        This application uses a Machine Learning
        model (Random Forest Regression) to estimate
        smartphone addiction levels based on
        daily smartphone usage patterns.
        """
    )

    st.divider()

    st.markdown("### 📊 Features")

    st.markdown("""
    - AI-based prediction
    - Usage analytics
    - Personalized suggestions
    - Digital wellness checklist
    - Healthy lifestyle tips
    """)

    st.divider()

    st.markdown("### 🤖 Model Information")

    st.info("""
    Algorithm: Random Forest Regressor

    Output: Estimated score from 0 to 10

    Application: Digital Wellness Analysis
    """)

    st.divider()

    st.caption(
        "Educational project | Not a medical diagnosis"
    )


# ==========================================================
# 5. HEADER
# ==========================================================

st.markdown("""
<div class="hero">

    <h1>📱 Smartphone Addiction Predictor</h1>

    <p>
    Understand your smartphone habits.
    Analyze your digital lifestyle.
    Build a healthier relationship with technology.
    </p>

    <p>
    ✨ Powered by Machine Learning
    </p>

</div>
""", unsafe_allow_html=True)


# ==========================================================
# 6. INTRODUCTION
# ==========================================================

st.markdown(
    '<p class="section-title">👋 Welcome to Your Digital Wellness Dashboard</p>',
    unsafe_allow_html=True
)

st.write(
    "Enter your daily smartphone usage details below "
    "to receive an estimated usage score and personalized "
    "recommendations."
)

st.divider()


# ==========================================================
# 7. USER INPUT FORM
# ==========================================================

st.markdown(
    '<p class="section-title">📝 Enter Your Usage Details</p>',
    unsafe_allow_html=True
)

st.caption(
    "Fill in all fields. All values should represent your daily usage."
)

with st.form("prediction_form"):

    col1, col2 = st.columns(2)

    # LEFT COLUMN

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

    # RIGHT COLUMN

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

    st.write("")

    submitted = st.form_submit_button(
        "🔍 Predict My Smartphone Usage Level",
        use_container_width=True
    )


# ==========================================================
# 8. INPUT VALIDATION AND PREDICTION
# ==========================================================

if submitted:

    # Check empty inputs

    values = [
        daily_usage,
        social_media,
        gaming,
        apps,
        phone_checks,
        sleep
    ]

    if any(value is None for value in values):

        st.session_state.pop("prediction_result", None)

        st.error(
            "⚠️ Please fill in all the fields before predicting."
        )

    elif daily_usage == 0:

        st.session_state.pop("prediction_result", None)

        st.error(
            "Daily Usage Hours must be greater than zero."
        )

    elif social_media + gaming > daily_usage:

        st.session_state.pop("prediction_result", None)

        st.error(
            "Social Media + Gaming hours cannot exceed "
            "Daily Usage Hours."
        )

    elif sleep == 0:

        st.session_state.pop("prediction_result", None)

        st.warning(
            "Please enter your actual sleep hours."
        )

    else:

        try:

            # Prepare model input using original feature names

            input_values = {
                "Daily_Usage_Hours": daily_usage,
                "Social_Media_Hours": social_media,
                "Gaming_Hours": gaming,
                "Apps_Used_Daily": apps,
                "Phone_Checks_Per_Day": phone_checks,
                "Sleep_Hours": sleep
            }

            # Ensure feature order matches model training

            input_data = pd.DataFrame(
                [[input_values[feature] for feature in feature_names]],
                columns=feature_names
            )

            # Model prediction

            prediction = float(
                model.predict(input_data)[0]
            )

            prediction = max(0.0, min(10.0, prediction))

            # Store result to preserve it after UI interactions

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
# 9. DISPLAY RESULTS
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

    # Determine category

    if prediction <= 3:

        category = "Low"
        color = "#16A34A"
        background = "#DCFCE7"

        message = (
            "🎉 Great job! Keep maintaining your healthy "
            "digital habits."
        )

        description = (
            "Your estimated smartphone usage level is low. "
            "You appear to be maintaining a balanced digital "
            "routine. Continue using your smartphone productively "
            "and spend time on offline activities."
        )

        action_title = "🌱 Maintain Your Healthy Habits"

    elif prediction <= 6:

        category = "Moderate"
        color = "#D97706"
        background = "#FEF3C7"

        message = (
            "💡 You're doing okay, but there's room for improvement!"
        )

        description = (
            "Your estimated smartphone usage level is moderate. "
            "Consider reducing unnecessary screen time, limiting "
            "social media usage, and creating a healthier daily routine."
        )

        action_title = "💡 Small Changes Make a Big Difference"

    else:

        category = "High"
        color = "#DC2626"
        background = "#FEE2E2"

        message = (
            "❤️ It's time to take control of your screen time!"
        )

        description = (
            "Your estimated smartphone usage level is high. "
            "Consider setting app limits, taking regular breaks, "
            "and reducing unnecessary phone usage. Small changes "
            "can help you build healthier digital habits."
        )

        action_title = "❤️ Start Building Healthier Habits"


    # ======================================================
    # 10. RESULT HEADER
    # ======================================================

    st.divider()

    st.markdown(
        '<p class="section-title">📊 Your Prediction Results</p>',
        unsafe_allow_html=True
    )

    st.caption(
        "Here is your estimated smartphone usage assessment."
    )

    # Metric cards

    col1, col2, col3 = st.columns(3)

    with col1:

        st.metric(
            "Prediction Score",
            f"{prediction:.2f} / 10"
        )

    with col2:

        st.metric(
            "Estimated Category",
            category
        )

    with col3:

        st.metric(
            "Daily Screen Time",
            f"{daily_usage:.1f} Hours"
        )


    # ======================================================
    # 11. PERSONALIZED RESULT MESSAGE
    # ======================================================

    st.markdown(
        f"""
        <div class="result-card"
             style="background-color:{background};
                    border-left:7px solid {color};">

            <h2 style="color:{color};">
                {message}
            </h2>

            <p>{description}</p>

            <h3 style="color:{color};">
                Your Estimated Level: {category}
            </h3>

        </div>
        """,
        unsafe_allow_html=True
    )


    # ======================================================
    # 12. SCORE INDICATOR
    # ======================================================

    st.markdown("### 📈 Smartphone Usage Score")

    st.progress(int(prediction * 10))

    st.caption(
        f"You scored {prediction:.2f} out of 10."
    )

    st.markdown(
        """
        <div style="display:flex; justify-content:space-between;
                    font-size:13px; color:#64748B;">
            <span>0 - Low</span>
            <span>3 - Moderate begins</span>
            <span>6 - High begins</span>
            <span>10</span>
        </div>
        """,
        unsafe_allow_html=True
    )


    # ======================================================
    # 13. USAGE ANALYTICS DASHBOARD
    # ======================================================

    st.divider()

    st.markdown(
        '<p class="section-title">📈 Your Usage Analytics</p>',
        unsafe_allow_html=True
    )

    st.write(
        "Explore how you spend your time on your smartphone."
    )

    tab1, tab2 = st.tabs([
        "📊 Activity Analysis",
        "💤 Sleep Analysis"
    ])

    with tab1:

        chart_data = pd.DataFrame({
            "Activity": [
                "Social Media",
                "Gaming",
                "Other Smartphone Usage"
            ],

            "Hours": [
                social_media,
                gaming,
                max(0, daily_usage - social_media - gaming)
            ]
        })

        st.bar_chart(
            chart_data.set_index("Activity"),
            color="#3B82F6"
        )

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Social Media",
            f"{social_media:.1f} Hrs"
        )

        col2.metric(
            "Gaming",
            f"{gaming:.1f} Hrs"
        )

        col3.metric(
            "Other Usage",
            f"{max(0, daily_usage - social_media - gaming):.1f} Hrs"
        )

    with tab2:

        col1, col2 = st.columns(2)

        with col1:

            st.metric(
                "Daily Sleep",
                f"{sleep:.1f} Hours"
            )

            if sleep >= 7:

                st.success(
                    "Your sleep duration meets the general "
                    "adult sleep recommendation."
                )

            else:

                st.warning(
                    "Your sleep duration is below the "
                    "general adult recommendation of 7 hours."
                )

        with col2:

            st.metric(
                "Phone Checks",
                f"{phone_checks}"
            )

            st.metric(
                "Apps Used",
                f"{apps}"
            )


    # ======================================================
    # 14. PERSONALIZED RECOMMENDATIONS
    # ======================================================

    st.divider()

    st.markdown(
        '<p class="section-title">💡 Personalized Recommendations</p>',
        unsafe_allow_html=True
    )

    st.markdown(f"### {action_title}")

    recommendations = []

    # Category-based recommendations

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
            "Consider seeking professional support if phone use "
            "is disrupting your daily life."
        ])

    # Additional recommendations based on actual inputs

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

    # Remove duplicate recommendations

    recommendations = list(dict.fromkeys(recommendations))

    for i, recommendation in enumerate(recommendations, 1):

        st.markdown(
            f"""
            <div class="info-card" style="margin-bottom:10px;">
                <b style="color:#2563EB;">{i}.</b>
                {recommendation}
            </div>
            """,
            unsafe_allow_html=True
        )


    # ======================================================
    # 15. DAILY DIGITAL WELLNESS CHECKLIST
    # ======================================================

    st.divider()

    st.markdown(
        '<p class="section-title">✅ Daily Digital Wellness Challenge</p>',
        unsafe_allow_html=True
    )

    st.write(
        "Complete these healthy habits to build a better "
        "relationship with your smartphone."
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

            if st.checkbox(
                habit,
                key=f"wellness_{i}"
            ):

                completed += 1

    progress = completed / len(habits)

    st.progress(progress)

    st.write(
        f"### 🏆 Your Daily Progress: {completed}/{len(habits)}"
    )

    if completed == 5:

        st.balloons()

        st.success(
            "Excellent! You completed all your digital wellness habits!"
        )

    elif completed >= 3:

        st.success(
            "Great progress! Keep building your healthy habits."
        )

    else:

        st.info(
            "Every small step counts. Keep working towards a healthier routine!"
        )


    # ======================================================
    # 16. HEALTHY DIGITAL HABITS
    # ======================================================

    st.divider()

    st.markdown(
        '<p class="section-title">🌟 Healthy Digital Habits</p>',
        unsafe_allow_html=True
    )

    col1, col2, col3 = st.columns(3)

    with col1:

        st.markdown("""
        <div class="info-card">
            <h3>🌙 Better Sleep</h3>
            <p>
            Avoid unnecessary smartphone usage before bedtime.
            Maintain a consistent sleeping routine.
            </p>
        </div>
        """, unsafe_allow_html=True)

    with col2:

        st.markdown("""
        <div class="info-card">
            <h3>🚶 Stay Active</h3>
            <p>
            Spend time walking, exercising, reading,
            and participating in offline activities.
            </p>
        </div>
        """, unsafe_allow_html=True)

    with col3:

        st.markdown("""
        <div class="info-card">
            <h3>📵 Take Breaks</h3>
            <p>
            Take regular breaks from your smartphone
            and focus on important daily activities.
            </p>
        </div>
        """, unsafe_allow_html=True)


    # ======================================================
    # 17. DISCLAIMER
    # ======================================================

    st.divider()

    st.warning(
        """
        ⚠️ Disclaimer:

        This application provides estimated smartphone usage
        scores based on a Machine Learning model and its
        training dataset.

        Low, Moderate, and High categories are illustrative
        score ranges, not clinically validated diagnostic
        thresholds.

        This application is intended for educational and
        digital wellness awareness purposes only.
        It is not a medical diagnosis.
        """
    )


# ==========================================================
# 18. FOOTER
# ==========================================================

st.markdown("""
<div class="footer">

    <hr>

    <p>
    📱 Smartphone Addiction Prediction System
    </p>

    <p>
    Built with Python | Streamlit | Pandas | Scikit-learn
    </p>

    <p>
    AI-Powered Digital Wellness Application
    </p>

</div>
""", unsafe_allow_html=True)


          
