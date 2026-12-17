
import streamlit as st
import pandas as pd
import joblib

# --------------------------------------------------
# 1. LOAD MODEL AND FEATURES
# --------------------------------------------------

model = joblib.load("smartphone_addiction_model.pkl")
feature_names = joblib.load("feature_names.pkl")


# --------------------------------------------------
# 2. PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Smartphone Addiction Predictor",
    page_icon="📱",
    layout="wide"
)


# --------------------------------------------------
# 3. HEADER
# --------------------------------------------------

st.title("📱 Smartphone Addiction Prediction")
st.markdown(
    "Analyze smartphone usage patterns and predict "
    "an estimated smartphone addiction level."
)

st.divider()


# --------------------------------------------------
# 4. SIDEBAR
# --------------------------------------------------

st.sidebar.title("📊 About the Project")

st.sidebar.info(
    "This application uses a Random Forest Regression "
    "model to estimate smartphone addiction levels "
    "based on user activity."
)

st.sidebar.caption(
    "Educational tool only — not a medical diagnosis."
)


# --------------------------------------------------
# 5. USER INPUT FORM
# --------------------------------------------------

st.subheader("📝 Enter Your Usage Details")

with st.form("prediction_form"):

    col1, col2 = st.columns(2)

    with col1:

        st.markdown("### 📱 Screen Time Details")

        daily_usage = st.number_input(
            "Daily Usage Hours",
            min_value=0.0,
            max_value=24.0,
            value=None,
            step=0.5
        )

        social_media = st.number_input(
            "Social Media Hours",
            min_value=0.0,
            max_value=24.0,
            value=None,
            step=0.5
        )

        gaming = st.number_input(
            "Gaming Hours",
            min_value=0.0,
            max_value=24.0,
            value=None,
            step=0.5
        )

    with col2:

        st.markdown("### ⚙️ Smartphone Activity")

        apps = st.number_input(
            "Apps Used Daily",
            min_value=0,
            max_value=100,
            value=None
        )

        phone_checks = st.number_input(
            "Phone Checks Per Day",
            min_value=0,
            max_value=1000,
            value=None 
        )

        sleep = st.number_input(
            "Sleep Hours",
            min_value=0.0,
            max_value=24.0,
            value=None,
            step=0.5
        )

    submitted = st.form_submit_button(
        "🔍 Predict Addiction Level",
        use_container_width=True
    )


# --------------------------------------------------
# 6. INPUT VALIDATION AND PREDICTION
# --------------------------------------------------

if submitted:

    total_activity = social_media + gaming

    if daily_usage == 0:
        st.error(
            "Daily Usage Hours must be greater than zero."
        )

    elif total_activity > daily_usage:
        st.error(
            "Social Media + Gaming hours cannot exceed "
            "Daily Usage hours!"
        )

    elif sleep == 0:
        st.warning(
            "Please enter your actual sleep hours."
        )

    else:

        st.success("Your input details are valid!")

        # Prepare input data
        input_data = pd.DataFrame(
            [[
                daily_usage,
                social_media,
                gaming,
                apps,
                phone_checks,
                sleep
            ]],
            columns=feature_names
        )

        # Model prediction
        prediction = float(model.predict(input_data)[0])

        prediction = max(0.0, min(10.0, prediction))


        # --------------------------------------------------
        # 7. PREDICTION RESULTS
        # --------------------------------------------------

        st.divider()
        st.subheader("📊 Prediction Results")

        if prediction <= 3:
            category = "Low"
        elif prediction <= 6:
            category = "Moderate"
        else:
            category = "High"

        col1, col2 = st.columns(2)

        with col1:
            st.metric(
                "Predicted Addiction Level",
                f"{prediction:.2f} / 10"
            )

        with col2:
            st.metric(
                "Estimated Category",
                category
            )

        # Progress indicator
        st.write("### Addiction Level Indicator")

        st.progress(
            int(prediction * 10)
        )


        # --------------------------------------------------
        # 8. USAGE DASHBOARD
        # --------------------------------------------------

        st.divider()
        st.subheader("📈 Smartphone Usage Dashboard")

        chart_data = pd.DataFrame({
            "Activity": [
                "Daily Usage",
                "Social Media",
                "Gaming",
                "Sleep"
            ],
            "Hours": [
                daily_usage,
                social_media,
                gaming,
                sleep
            ]
        })

        st.bar_chart(
            chart_data.set_index("Activity")
        )


        # --------------------------------------------------
        # 9. PERSONALIZED SUGGESTIONS
        # --------------------------------------------------

        st.divider()
        st.subheader("💡 Personalized Suggestions")

        suggestions = []

        if daily_usage > 6:
            suggestions.append(
                "Try reducing your overall daily screen time."
            )

        if social_media > 3:
            suggestions.append(
                "Set daily limits for social media applications."
            )

        if gaming > 3:
            suggestions.append(
                "Consider scheduling specific gaming hours."
            )

        if sleep < 7:
            suggestions.append(
                "Try maintaining a regular sleep schedule."
            )

        if not suggestions:
            suggestions.append(
                "Continue maintaining a balanced smartphone routine."
            )

        for suggestion in suggestions:
            st.info(suggestion)


        # --------------------------------------------------
        # 10. DISCLAIMER
        # --------------------------------------------------

        st.caption(
            "Note: Predictions are estimates based on the "
            "training dataset. Categories are illustrative "
            "and are not clinical diagnostic thresholds."
        )
