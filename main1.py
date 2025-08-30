import pickle
import streamlit as st
import pandas as pd
from suggestion_function import library_catalog, get_high_quality_image

# ---- Page setup ----
st.set_page_config(page_title="Discover Books", page_icon="📚", layout="wide")

# ---- Colorful Gradient Background ----
page_bg = """
<style>
.stApp {
    background: linear-gradient(135deg, #ffecd2 0%, #fcb69f 25%, #ff9a9e 50%, #a1c4fd 75%, #c2e9fb 100%);
    background-attachment: fixed;
    background-size: cover;
}
.block-container {
    padding-top: 2rem;
}
h1 {
    font-size: 3rem !important;
    font-weight: 900 !important;
    color: #1e3a8a !important;  /* Royal blue */
    text-shadow: 1px 1px 2px rgba(0,0,0,0.15); /* subtle shadow for depth */
}
</style>
"""
st.markdown(page_bg, unsafe_allow_html=True)

# ---- Load data ----
with open('library_catalog.pkl', 'rb') as obj1:
    data = pickle.load(obj1)

book_dict = data['book_dictionary']
df = data['df']

# ---- Header ----
st.markdown("""
<div style="text-align:center; margin-bottom: 1rem;">
  <h1>📖 Discover Books</h1>
  <p style="color:#1e3a8a;margin:0; font-size:1.2rem;">
    Explore vibrant recommendations from your library
  </p>
  <hr style="width:50%; margin:auto; border:1px solid #1e3a8a; opacity:0.3;">
</div>
""", unsafe_allow_html=True)

# ---- Controls ----
book = st.selectbox("Select a seed book", list(book_dict.keys()))
show = st.button("🔍 Show Suggestions")

# ---- Helpers ----
def render_stars(rating, max_stars=5):
    try:
        r = float(rating)
    except Exception:
        r = 0
    r = min(max(r, 0), max_stars)
    filled = "⭐" * int(round(r))
    empty = "☆" * (max_stars - int(round(r)))
    return filled + empty

def format_year(y):
    try:
        return int(float(y))
    except Exception:
        return "—"

def get_row(title: str):
    rows = df.loc[df["title"] == title]
    if rows.empty:
        return None
    return rows.iloc[0]

# ---- Suggestions ----
if show and book:
    with st.spinner("Finding great books…"):
        book_list = library_catalog(book, book_dict, n=9)  # show 9 books (3 rows x 3 cols)

    # Create 3-column layout
    for row_start in range(0, len(book_list), 3):
        cols = st.columns(3, gap="large")
        for idx, title in enumerate(book_list[row_start:row_start+3]):
            row = get_row(title)
            if row is None:
                continue

            image_url = row.get("image_url", "")

            # ✅ Handle missing covers with placeholder
            if not image_url or pd.isna(image_url):
                link = "https://via.placeholder.com/180x260.png?text=No+Cover"
            else:
                link = get_high_quality_image(image_url, width=220, height=320)

            author = row.get("authors", "—")
            year = format_year(row.get("original_publication_year", None))
            description = row.get("description", "No description available.")
            rating = row.get("average_rating", 4.0)

            with cols[idx]:
                st.image(link, width=180)
                st.markdown(f"<h3 style='margin: 0.5rem 0 0; color:#1e3a8a;'>{title}</h3>", unsafe_allow_html=True)
                st.write(f"**Author:** {author}")
                st.write(f"**Year:** {year}")
                try:
                    r = float(rating)
                    st.write(f"**Rating:** {render_stars(r)} ({r:.1f})")
                except Exception:
                    st.write("**Rating:** —")

                with st.expander("📖 Description"):
                    st.write(description)

# ---- Footer ----
st.caption("🔄 Change the seed book above to discover more recommendations!")











