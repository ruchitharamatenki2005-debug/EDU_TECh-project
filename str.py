import streamlit as st 
import requests
import google.generativeai as genai

genai.configure(api_key="AIzaSyD5rItGUqTHbXs7buDx30tnkjoaql5stb0")
model = genai.GenerativeModel(model_name="gemini-2.0-flash")


st.title("📚 Edutech Learning Platform")


pages = {
    "📄 Submit Learning Data": "submit",
    "📌 Recommendation": "recommend",
    "💬 Feedback": "feedback",
    "🤖 Chat Tutor": "tutor"
}
selection = st.sidebar.selectbox("Choose the page", list(pages.keys()))
page = pages[selection]


if page == "submit":
    st.header("📄 Submit Learning Form")
    with st.form("submit_form"):
        user_id = st.number_input("User ID", min_value=1, step=1)
        topic = st.selectbox("Topics", [
            "Algebra", "Trigonometry", "Probability", "Statistics",
            "Calculus", "Limits", "Functions", "Derivatives", "Linear Equations"
        ])
        time_spent = st.slider("Time Spent (minutes)", 1, 100)
        quiz_score = st.slider("Quiz Score", 0, 100)
        preference = st.selectbox("Learning Preference", ["Visuals", "Text", "Audio", "Interactive"])
        feedback = st.text_area("Feedback")
        rating = st.slider("Rating", 1, 5)
        submit = st.form_submit_button("Submit")

        if submit:
            data = {
                "user_id": user_id,
                "topic": topic,
                "time_spent": time_spent,
                "quiz_score": quiz_score,
                "preference": preference,
                "feedback": feedback,
                "rating": rating
            }
            try:
                res = requests.post("http://127.0.0.1:8000/submit", json=data)
                response = res.json()
                message = response.get("Message", "No message returned.")
                st.success(message)
            except Exception as e:
                st.error(f"Error: {e}")


elif page == "feedback":
    st.header("💬 Feedback Sentiment Analysis")
    feedback_text = st.text_area("Your Feedback:")
    if st.button("Submit Feedback"):
        if feedback_text.strip():
            try:
                res = requests.post("http://127.0.0.1:8000/feedback", json={"feedback": feedback_text})
                response = res.json()
                sentiment = response.get("Feedback", "Unknown")

                # Emoji for sentiment
                emoji = "😊" if "positive" in sentiment.lower() else \
                        "☹️" if "negative" in sentiment.lower() else "😐"

                st.write(f"**Sentiment:** {sentiment} {emoji}")
            except Exception as e:
                st.error(f"Error: {e}")
        else:
            st.warning("Please enter some feedback before submitting.")


elif page == "tutor":
    st.header("🤖 AI Tutor ChatBot")
    prompt = st.text_input("Ask Your Doubts:")
    chat = model.start_chat(history=[])

    if st.button("Ask Tutor"):
        if prompt.strip():
            try:
                res = chat.send_message(prompt)
                st.write("📘 Tutor's Response:")
                st.write(res.text)
            except Exception as e:
                st.error(f"Error: {e}")
        else:
            st.warning("Please enter a question.")


elif page == "recommend":
    st.header("📌 Personalized Topic Recommendation")
    user_id = st.number_input("Enter User ID", min_value=1, step=1)
    if st.button("Get Recommendations"):
        try:
            res = requests.get(f"http://127.0.0.1:8000/get_recommend/{user_id}")
            response = res.json()
            recommendations = response.get("recommend", [])
            if recommendations:
                st.success("Recommended Topics:")
                for topic in recommendations:
                    st.write(f"✅ {topic}")
            else:
                st.warning("No recommendations found.")
        except Exception as e:
            st.error(f"Error: {e}")
