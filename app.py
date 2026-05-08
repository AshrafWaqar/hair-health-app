import streamlit as st
from PIL import Image
import tempfile
import traceback

st.set_page_config(page_title="Hair Health Detection App", layout="centered")

st.title("Hair Health Detection App")
st.write("Upload a hair/scalp photo to get a health report.")

try:
    from analyzer import HairAnalyzer
    from scorer import HairScorer
    from recommender import HairRecommender

    uploaded_file = st.file_uploader(
        "Upload hair/scalp image",
        type=["jpg", "jpeg", "png", "webp"]
    )

    if uploaded_file is not None:
        image = Image.open(uploaded_file).convert("RGB")
        st.image(image, caption="Uploaded Image", use_container_width=True)

        with tempfile.NamedTemporaryFile(delete=False, suffix=".jpg") as temp_file:
            image.save(temp_file.name)
            image_path = temp_file.name

        analyzer = HairAnalyzer()
        scorer = HairScorer()
        recommender = HairRecommender()

        analysis = analyzer.analyze(image_path)
        score_data = scorer.calculate_score(analysis)
        recommendations = recommender.generate(analysis)

        st.header("Hair Health Report")
        st.metric("Overall Score", f"{score_data['overall_score']}/100")
        st.subheader(f"Grade: {score_data['grade']}")

        st.subheader("Condition Scores")
        for key, value in analysis.items():
            st.write(f"{key.capitalize()}: {value}/100")
            st.progress(value / 100)

        st.subheader("Diet Recommendations")
        for item in recommendations["diet"]:
            st.write(f"- {item}")

        st.subheader("Lifestyle / Routine Changes")
        for item in recommendations["lifestyle"]:
            st.write(f"- {item}")

        st.subheader("Product Recommendations")
        for item in recommendations["products"]:
            st.write(f"- {item}")

except Exception:
    st.error("There is an error in your app code.")
    st.code(traceback.format_exc())