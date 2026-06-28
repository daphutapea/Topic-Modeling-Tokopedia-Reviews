import streamlit as st

st.set_page_config(
    page_title="Tokopedia Review Insights",
    page_icon="🛒",
    layout="wide",
)

st.sidebar.title("🛒 Tokopedia Review Insights")
st.sidebar.caption("NLP topic modeling on Indonesian product reviews")
page = st.sidebar.radio("Navigate", ["Home", "Methodology", "EDA", "Predict Theme", "Submit a Review"])
st.sidebar.markdown("---")
st.sidebar.caption("FTDS-040-HCK - Group 001")


def home():
    st.title("🛒 Tokopedia Review Insights")
    st.markdown(
        """
Understand **what customers actually praise and complain about** in Indonesian Tokopedia
reviews, not just whether a review is good or bad, but the *topic* behind it.

This app accompanies our topic-modeling project (BERTopic on the PRDECT-ID dataset). It includes
three parts:

- **📊 EDA** - explore the reviews: sentiment balance, themes, emotions, categories.
- **🔮 Predict Theme** - paste any review and get its predicted theme (praise vs complaint).
- **📝 Submit a Review** - add a new review to our database (data collection for the pipeline).

**How It Works:** 

Each review is turned into a numerical vector with a multilingual language model, then matched to the closest of the themes our model discovered - 8 themes customers
praise and 9 they complain about.
        """
    )
    c1, c2 = st.columns(2)
    c1.info("Praise Themes: product quality, packaging, seller service, fast delivery, value, ...")
    c2.warning("Complaint Themes: item not as described, poor quality, slow delivery, defective, ...")
    st.caption("Use the sidebar to navigate. Start with **Predict Theme** for a quick demo.")


if page == "Home":
    home()
elif page == "Methodology":
    import methodology
    methodology.run()
elif page == "EDA":
    import eda
    eda.run()
elif page == "Predict Theme":
    import prediction
    prediction.run()
else:
    import utils.testInput as testInput
    testInput.run()
