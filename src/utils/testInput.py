import streamlit as st
from sqlalchemy import text

from utils.db_connection import get_connection


def _insert(product, rating, review):
    conn = get_connection()
    with conn.session as session:
        session.execute(
            text("INSERT INTO user_input (product, rating, review) "
                 "VALUES (:product, :rating, :review)"),
            {"product": product, "rating": rating, "review": review},
        )
        session.commit()


def run():
    st.header("📝 Submit a Review")
    st.write("Add a new customer review to the database. This is how we collect fresh data to "
             "keep the analysis up to date (the data-engineering side of the project).")

    with st.form("review_form"):
        product = st.text_input("Product")
        rating = st.slider("Rating", min_value=1, max_value=5, value=5)
        review = st.text_area("Review")
        submit = st.form_submit_button("Submit", type="primary")

    if submit:
        if not product.strip() or not review.strip():
            st.warning("Please complete all fields.")
            return
        try:
            _insert(product.strip(), rating, review.strip())
            st.success("Review successfully saved!")
        except Exception as e:
            st.error("Could not save to the database - check the Supabase connection / secrets.")
            st.caption(f"Details: {e}")
