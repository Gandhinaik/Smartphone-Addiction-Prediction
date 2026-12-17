
import streamlit as st
import pandas as pd
import joblib

# Load model and feature names
model = joblib.load("smartphone_addiction_model.pkl")
feature_names = joblib.load("feature_names.pkl")

# Page configuration
st.set_page_config(
    page_title="Smartphone Addiction Predictor",
    page_icon="📱",
    layout="wide"
)

# Title
st.title("📱 Smartphone Addiction Prediction")
st.write("Analyze smartphone usage and predict an estimated addiction level.")

# Sidebar
st.sidebar.title("About the Project")
st.sidebar.info(
    "This application uses a Random Forest Regression model "
    "to estimate smartphone addiction levels."
)

st.sidebar.caption("Educational tool only — not a medical diagnosis.")

# Input form
st.subheader("Enter Your Usage Details")

with st.form("prediction_form"):

    col1, col2 = st.columns(2)
aachyuth=social_media+gaming 
        if aachyuth > daily_usage:
             st.error("Error: Social Media + Gaming hours cannot exceed Daily Usage!")
       
        else:
          st.success("Your daily usage hours are valid!")    

    with col1:
        daily_usage = st.number_input(
            "Daily Usage Hours", 0.0, 24.0, 0.0
        )

        social_media = st.number_input(
            "Social Media Hours", 0.0, 24.0, 0.0
        )

        gaming = st.number_input(
            "Gaming Hours", 0.0, 24.0, 0.0
        )
        
   
            

    with col2:
        apps = st.number_input(
            "Apps Used Daily", 0, 100, 0
        )

        phone_checks = st.number_input(
            "Phone Checks Per Day", 0, 1000, 0
        )

        sleep = st.number_input(
            "Sleep Hours", 0.0, 24.0, 0.0
        )

    submitted = st.form_submit_button(
        "Predict Addiction Level",
        use_container_width=True
    )

# Prediction
if submitted:

    input_data = pd.DataFrame(
        [[daily_usage, social_media, gaming,
          apps, phone_checks, sleep]],
        columns=feature_names
    )

    prediction = float(model.predict(input_data)[0])

    # Display results
    st.divider()
    st.subheader("Prediction Results")

    col1, col2 = st.columns(2)

    with col1:
        st.metric(
            "Predicted Addiction Level",
            f"{prediction:.2f} / 10"
        )

    with col2:
        if prediction <= 3:
            category = "Low"
        elif prediction <= 6:
            category = "Moderate"
        else:
            category = "High"

        st.metric("Estimated Category", category)

    # Progress bar
    st.write("### Addiction Level Indicator")
    st.progress(min(max(int(prediction * 10), 0), 100))

    # Usage dashboard
    st.write("### Your Smartphone Usage Dashboard")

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

    # Personalized suggestions
    st.write("### Suggestions")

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
        st.info("💡 " + suggestion)

    st.caption(
        "The prediction is an estimate based on the training dataset. "
        "The category ranges are illustrative, not clinical thresholds."
    )


