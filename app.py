import streamlit as st
from script_generator import generate_script
from utils.formatter import format_script

st.set_page_config(page_title="🎬 Documentary Generator", layout="wide")

# ----------- Custom Clean Styling ----------- #
st.markdown("""
<style>
.main-title {
    font-size: 40px;
    font-weight: bold;
    text-align: center;
}
.sub-title {
    text-align: center;
    color: gray;
}
.stButton>button {
    width: 100%;
    height: 50px;
    font-size: 18px;
}
</style>
""", unsafe_allow_html=True)

st.markdown('<p class="main-title">🎬 Personalized Documentary Script Generator</p>', unsafe_allow_html=True)
st.markdown('<p class="sub-title">Create cinematic AI-powered documentary scripts</p>', unsafe_allow_html=True)

st.divider()

# ----------- Two Column Layout ----------- #

col1, col2 = st.columns(2)

with col1:
    name = st.text_input("👤 Name")
    profession = st.text_input("💼 Profession")
    location = st.text_input("📍 Location")

with col2:
    scenario = st.selectbox(
        "🎬 Select Scenario",
        [
            "Biography",
            "Historical Event",
            "Startup Journey",
            "Sports Legend",
            "Travel Documentary",
            "Motivational Story"
        ]
    )

    tone = st.selectbox(
        "🎭 Select Tone",
        ["Inspirational", "Emotional", "Cinematic", "Dramatic", "Motivational"]
    )

st.divider()

if st.button("🚀 Generate Documentary"):
    if name and profession and location:
        with st.spinner("Generating cinematic documentary... 🎥"):
            raw_script = generate_script(name, profession, location, tone, scenario)
            formatted_script = format_script(raw_script)

        st.success("Script Generated Successfully!")

        st.text_area("📜 Documentary Script", formatted_script, height=500)

    else:
        st.error("Please fill all fields.")
