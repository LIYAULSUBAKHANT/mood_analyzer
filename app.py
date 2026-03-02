import streamlit as st
import matplotlib.pyplot as plt

st.set_page_config(page_title="AI Mood Analyzer Pro", layout="centered")
st.title("🤖 AI Mood Analyzer Pro")
st.write("Enter a sentence and this AI will analyze your emotional state.")

text = st.text_area("Type your message here:")

# Emotion keyword database
positive_words = ["happy", "great", "love", "awesome", "excited", "good", "amazing", "fantastic"]
negative_words = ["sad", "bad", "angry", "upset", "hate", "tired", "depressed", "cry"]
stress_words = ["exam", "deadline", "pressure", "stress", "anxious", "worry", "tension"]

if "history" not in st.session_state:
    st.session_state.history = []

if st.button("Analyze Mood"):

    if not text:
        st.warning("Please enter some text.")
    else:
        text_lower = text.lower()

        score_positive = sum(word in text_lower for word in positive_words)
        score_negative = sum(word in text_lower for word in negative_words)
        score_stress = sum(word in text_lower for word in stress_words)

        total_score = score_positive + score_negative + score_stress

        if total_score == 0:
            mood = "Neutral"
            confidence = 50
        else:
            confidence = (max(score_positive, score_negative, score_stress) / total_score) * 100

            if score_positive > score_negative and score_positive > score_stress:
                mood = "Positive"
            elif score_negative > score_positive and score_negative > score_stress:
                mood = "Negative"
            else:
                mood = "Stressed"

        # Save history
        st.session_state.history.append(mood)

        # Display Mood
        if mood == "Positive":
            st.success(f"😊 Detected Mood: {mood}")
        elif mood == "Negative":
            st.error(f"😞 Detected Mood: {mood}")
        elif mood == "Stressed":
            st.warning(f"😰 Detected Mood: {mood}")
        else:
            st.info("😐 Neutral Mood Detected")

        st.write(f"Confidence Level: {confidence:.2f}%")

        # Chart
        st.subheader("📊 Emotion Breakdown")
        emotions = ["Positive", "Negative", "Stress"]
        scores = [score_positive, score_negative, score_stress]

        fig, ax = plt.subplots()
        ax.bar(emotions, scores)
        st.pyplot(fig)

        # Smart Suggestions
        st.subheader("💡 AI Suggestion")
        if mood == "Negative":
            st.write("Take a short break, talk to someone you trust, and do something relaxing.")
        elif mood == "Stressed":
            st.write("Try deep breathing or short walks to reduce stress.")
        elif mood == "Positive":
            st.write("Keep up the positive energy! 😊")
        else:
            st.write("Stay balanced and maintain healthy habits.")

        st.markdown("---")
        st.subheader("🧠 AI Logic Explanation")
        st.write("""
        This system uses rule-based NLP emotion detection.
        It counts emotional keywords and calculates a confidence score.
        The mood with highest frequency is selected as the predicted emotional state.
        """)

# Mood History
if st.session_state.history:
    st.subheader("📈 Mood History")
    st.write(st.session_state.history)