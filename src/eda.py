import os
import pandas as pd
import altair as alt
import streamlit as st

from utils.paths import ARTIFACTS

GREEN, RED = "#2e7d32", "#c62828"


@st.cache_data
def _load():
    return pd.read_csv(os.path.join(ARTIFACTS, "dashboard_data.csv"))


def run():
    st.header("📊 Exploratory Data Analysis")
    st.write("Tokopedia product reviews (PRDECT-ID), each tagged with its sentiment, emotion, "
             "and the theme our topic model assigned.")

    df = _load()

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Total reviews", f"{len(df):,}")
    c2.metric("Positive", f"{(df['Sentiment'] == 'Positive').mean() * 100:.0f}%")
    c3.metric("Negative", f"{(df['Sentiment'] == 'Negative').mean() * 100:.0f}%")
    c4.metric("Categories", df["Category"].nunique())

    st.subheader("Sentiment Distribution")
    sent = df["Sentiment"].value_counts().reset_index()
    sent.columns = ["Sentiment", "count"]
    st.altair_chart(
        alt.Chart(sent).mark_bar().encode(
            x=alt.X("Sentiment", sort=["Positive", "Negative"]),
            y="count",
            color=alt.Color("Sentiment",
                            scale=alt.Scale(domain=["Positive", "Negative"], range=[GREEN, RED]),
                            legend=None),
            tooltip=["Sentiment", "count"],
        ),
        use_container_width=True,
    )

    st.subheader("Top Themes")
    side = st.radio("Show themes for:", ["Negative", "Positive"], horizontal=True)
    sub = df[(df["Sentiment"] == side) & (df["theme"] != "Other")]
    themes = sub["theme"].value_counts().reset_index()
    themes.columns = ["theme", "count"]
    st.altair_chart(
        alt.Chart(themes).mark_bar(color=RED if side == "Negative" else GREEN).encode(
            x="count",
            y=alt.Y("theme", sort="-x", title=None),
            tooltip=["theme", "count"],
        ),
        use_container_width=True,
    )

    st.subheader("Emotion Within Each Sentiment")
    emo = df.groupby(["Sentiment", "Emotion"]).size().reset_index(name="count")
    st.altair_chart(
        alt.Chart(emo).mark_bar().encode(
            x=alt.X("Sentiment", sort=["Positive", "Negative"]),
            y="count",
            color="Emotion",
            tooltip=["Sentiment", "Emotion", "count"],
        ),
        use_container_width=True,
    )

    with st.expander("Browse The Data"):
        cols = ["Category", "Sentiment", "Emotion", "theme", "Customer Rating", "Customer Review"]
        st.dataframe(df[cols].head(300), use_container_width=True)
