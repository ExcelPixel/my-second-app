import streamlit as st

# --- APP SETUP ---
st.set_page_config(page_title="Lecture Companion", page_icon="📝")

st.title("📺 Lecture Companion")
st.caption("Study App generated for: Differentiation 01")

# --- SECTION 1: THE NOTES (What was on the board) ---
st.header("1. Lecture Formulas")
st.info("Here are the key formulas from the lecture:")

# The Gem would auto-fill these based on the video
col1, col2 = st.columns(2)
with col1:
    st.latex(r"\frac{d}{dx} x^n = n x^{n-1}")
    st.caption("Power Rule")
with col2:
    st.latex(r"\frac{d}{dx} \sin x = \cos x")
    st.caption("Trig Rule")

# --- SECTION 2: THE PRACTICE (Interactive Quiz) ---
st.divider()
st.header("2. Practice Problem")
st.write("Solve this problem based on the formulas above:")

# Problem: Differentiate y = x^5
st.markdown(r"### $y = x^5$")

# User Input
user_answer = st.text_input("What is dy/dx? (Type your answer like '5x^4')")

if st.button("Check Answer"):
    # Simple string check (The Gem can make this smarter)
    if user_answer.replace(" ", "") == "5x^4":
        st.balloons()
        st.success("Correct! You applied the Power Rule: n*x^(n-1)")
    else:
        st.error("Not quite. Remember the Power Rule: Bring the 5 down, subtract 1 from the power.")
        st.markdown(r"**Correct Answer:** $5x^4$")

# --- SECTION 3: SYNC STATUS ---
st.divider()
st.caption("✅ iPad Cloud Sync Active")
