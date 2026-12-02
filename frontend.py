import streamlit as st
import pandas as pd
import html

from engine.recommender import recommend_destination, tourist_df


# =========================================================
# 1. PAGE CONFIGURATION
# =========================================================

st.set_page_config(
    page_title="Explore India | Discover Your Next Escape",
    page_icon="🌿",
    layout="wide",
    initial_sidebar_state="collapsed"
)


# =========================================================
# 2. SESSION STATE
# =========================================================

defaults = {
    "results": None,
    "search_query": "",
    "results_heading": "Your Destinations",
    "previous_results": None,
    "previous_query": "",
    "previous_heading": "",
    "drilldown": False
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value


# =========================================================
# 3. CUSTOM CSS
# =========================================================

st.markdown("""
<style>

/* Main application */
.stApp {
    background: #F4F7F1;
    color: #203D32;
}

.block-container {
    max-width: 1200px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

/* Hero */
.hero {
    background: linear-gradient(
        125deg,
        #123D32,
        #28634B,
        #6A9471
    );
    padding: 48px 38px;
    border-radius: 24px;
    color: white;
    position: relative;
    overflow: hidden;
    margin-bottom: 30px;
}

.hero h1 {
    color: white;
    font-size: 42px;
    font-weight: 800;
    margin-bottom: 12px;
    position: relative;
    z-index: 2;
}

.hero p {
    color: #E0EEE2;
    font-size: 17px;
    position: relative;
    z-index: 2;
}

.hero::before {
    content: "";
    position: absolute;
    width: 350px;
    height: 220px;
    right: -50px;
    bottom: -155px;
    border-radius: 50%;
    background: #B8D1B5;
    opacity: 0.55;
    animation: float 7s ease-in-out infinite;
}

.hero::after {
    content: "";
    position: absolute;
    width: 280px;
    height: 180px;
    right: 170px;
    bottom: -140px;
    border-radius: 50%;
    background: #D5E5C9;
    opacity: 0.35;
    animation: float 9s ease-in-out infinite reverse;
}

@keyframes float {
    0%, 100% { transform: translateY(0); }
    50% { transform: translateY(-13px); }
}

/* Section headings */
.section-heading {
    color: #204A39;
    font-size: 25px;
    font-weight: 750;
    margin-top: 28px;
    margin-bottom: 12px;
}

/* Destination cards */
div[data-testid="stVerticalBlockBorderWrapper"] {
    background: #FFFFFF;
    border: 1px solid #E0E8DD;
    border-radius: 17px;
    padding: 12px;
    transition: all 0.25s ease;
}

div[data-testid="stVerticalBlockBorderWrapper"]:hover {
    border-color: #79A487;
    box-shadow: 0 7px 22px rgba(31, 76, 52, 0.09);
    transform: translateY(-3px);
}

/* Buttons */
.stButton > button,
.stFormSubmitButton > button {
    background: #28634B;
    color: white;
    border: 1px solid #28634B;
    border-radius: 10px;
    font-weight: 600;
    min-height: 42px;
    transition: 0.2s ease;
}

.stButton > button:hover,
.stFormSubmitButton > button:hover {
    background: #174533;
    color: white;
    border-color: #174533;
}

/* Search box */
.stTextInput input {
    border-radius: 12px;
    border: 1px solid #CBD9CD;
    min-height: 48px;
}

/* Destination icon panel */
.destination-icon {
    font-size: 38px;
    margin-bottom: 8px;
}

.meta {
    color: #718278;
    font-size: 13px;
}

.featured {
    background: linear-gradient(120deg, #DCEBDD, #F0F4E9);
    padding: 22px;
    border-radius: 17px;
    border-left: 5px solid #28634B;
    margin-bottom: 20px;
}

.featured h2 {
    color: #204A39;
    margin: 0;
}

.featured p {
    color: #526B59;
    margin-top: 8px;
}

.footer {
    text-align: center;
    color: #718278;
    padding: 20px;
}

</style>
""", unsafe_allow_html=True)


# =========================================================
# 4. DESTINATION ICON FUNCTION
# =========================================================

def get_destination_icon(tags):

    tag_text = str(tags).lower()

    # Check more specific categories first
    if "waterfall" in tag_text:
        return "💧"

    elif "wildlife" in tag_text or "sanctuary" in tag_text:
        return "🦌"

    elif "heritage" in tag_text or "historical" in tag_text:
        return "🏛️"

    elif "desert" in tag_text:
        return "🏜️"

    elif "lake" in tag_text:
        return "🏞️"

    elif "forest" in tag_text:
        return "🌲"

    elif "mountain" in tag_text or "alpine" in tag_text:
        return "⛰️"

    else:
        return "🌿"


# =========================================================
# 5. SEARCH FUNCTION
# =========================================================

def run_search(query, similar=False):

    query = str(query).strip()

    if not query:
        st.warning("Please enter a destination or interest.")
        return

    try:

        with st.spinner("🌿 Discovering beautiful destinations..."):

            results = recommend_destination(query)

        if results is None or len(results) == 0:

            st.warning("No destinations found. Try another search.")
            return

        if not isinstance(results, pd.DataFrame):
            results = pd.DataFrame(results)

        # Save previous results before exploring a destination
        if similar and st.session_state.results is not None:

            st.session_state.previous_results = (
                st.session_state.results.copy()
            )

            st.session_state.previous_query = (
                st.session_state.search_query
            )

            st.session_state.previous_heading = (
                st.session_state.results_heading
            )

        st.session_state.results = results
        st.session_state.search_query = query
        st.session_state.drilldown = similar

        if similar:
            st.session_state.results_heading = (
                f"Places similar to {query}"
            )
        else:
            st.session_state.results_heading = "Your Destinations"

    except Exception as error:

        st.error(f"Something went wrong: {error}")


# =========================================================
# 6. HERO SECTION
# =========================================================

st.markdown(
    """
    <div class="hero">
        <h1>Explore Incredible India 🌿</h1>
        <p>
            Your next escape is waiting.<br>
            Discover mountains, lakes, forests, wildlife
            and beautiful heritage destinations.
        </p>
    </div>
    """,
    unsafe_allow_html=True
)


# =========================================================
# 7. SEARCH SECTION
# =========================================================

st.markdown(
    '<div class="section-heading">Where would you like to go?</div>',
    unsafe_allow_html=True
)

with st.form("search_form"):

    col1, col2 = st.columns([5, 1])

    with col1:

        user_input = st.text_input(
            "Search",
            placeholder=(
                "Try Kedarnath, Uttarakhand or "
                "I love mountains and lakes"
            ),
            label_visibility="collapsed"
        )

    with col2:

        search_clicked = st.form_submit_button(
            "Explore →",
            use_container_width=True
        )

if search_clicked:
    run_search(user_input)


# =========================================================
# 8. CATEGORY EXPLORER
# =========================================================

st.markdown(
    '<div class="section-heading">Explore by category</div>',
    unsafe_allow_html=True
)

categories = {
    "⛰️ Mountains": "mountains",
    "🏞️ Lakes": "lakes",
    "🌲 Forests": "forests",
    "💧 Waterfalls": "waterfalls",
    "🦌 Wildlife": "wildlife",
    "🏛️ Heritage": "heritage",
    "🏜️ Deserts": "deserts"
}

category_cols = st.columns(4)

for i, (label, query) in enumerate(categories.items()):

    with category_cols[i % 4]:

        if st.button(
            label,
            key=f"category_{i}",
            use_container_width=True
        ):
            run_search(query)


# =========================================================
# 9. RESULTS SECTION
# =========================================================

if st.session_state.results is not None:

    results = st.session_state.results

    # Back button for similar destination exploration
    if st.session_state.drilldown:

        if st.button("← Back to previous recommendations"):

            st.session_state.results = (
                st.session_state.previous_results
            )

            st.session_state.search_query = (
                st.session_state.previous_query
            )

            st.session_state.results_heading = (
                st.session_state.previous_heading
            )

            st.session_state.drilldown = False

            st.rerun()

    st.markdown(
        f'<div class="section-heading">'
        f'{html.escape(st.session_state.results_heading)} ✨'
        f'</div>',
        unsafe_allow_html=True
    )

    st.caption(
        f"Search: {st.session_state.search_query}"
    )

    st.write(f"Found {len(results)} destinations.")

    # -----------------------------------------------------
    # Detect exact destination search
    # -----------------------------------------------------

    query = st.session_state.search_query.strip().casefold()

    exact_match = tourist_df[
        tourist_df["destination_name"]
        .fillna("")
        .astype(str)
        .str.strip()
        .str.casefold()
        == query
    ]

    # Show searched destination separately
    if not exact_match.empty and not st.session_state.drilldown:

        place = exact_match.iloc[0]

        place_name = place["destination_name"]
        place_state = place["state"]

        place_tags = place.get("environment_tags", "")

        icon = get_destination_icon(place_tags)

        st.markdown("### 📍 Your searched destination")

        st.markdown(
            f"""
            <div class="featured">
                <h2>{icon} {html.escape(str(place_name))}</h2>
                <p>📍 {html.escape(str(place_state))}, India</p>
                <p>Your selected destination</p>
            </div>
            """,
            unsafe_allow_html=True
        )

        st.markdown("### ✨ You may also like")

    # -----------------------------------------------------
    # Detect similarity score column
    # -----------------------------------------------------

    score_column = None

    possible_score_names = [
        "similarity_score",
        "Similarity_score",
        "Similarity_Score",
        "similarity Score"
    ]

    for column in possible_score_names:

        if column in results.columns:
            score_column = column
            break

    # Check if this is a state search
    is_state_search = (
        tourist_df["state"]
        .fillna("")
        .astype(str)
        .str.strip()
        .str.casefold()
        .eq(query)
        .any()
    )

    if score_column is None and not is_state_search:

        st.warning(
            "Similarity score column was not found in the "
            "recommendation results. Check the return statement "
            "in engine/recommender.py."
        )

    # -----------------------------------------------------
    # Destination cards
    # -----------------------------------------------------

    for start in range(0, len(results), 3):

        cols = st.columns(3)

        batch = results.iloc[start:start + 3]

        for col, (_, destination) in zip(cols, batch.iterrows()):

            with col:

                name = destination.get(
                    "destination_name",
                    "Unknown Destination"
                )

                state = destination.get(
                    "state",
                    "India"
                )

                tags = destination.get(
                    "environment_tags",
                    ""
                )

                # Handle missing values
                if pd.isna(state) or not str(state).strip():
                    state = "India"

                if pd.isna(tags):
                    tags = ""

                icon = get_destination_icon(tags)

                with st.container(border=True):

                    st.markdown(
                        f"<div class='destination-icon'>{icon}</div>",
                        unsafe_allow_html=True
                    )

                    st.markdown(f"### {name}")

                    st.markdown(
                        f"<div class='meta'>📍 "
                        f"{html.escape(str(state))}, India</div>",
                        unsafe_allow_html=True
                    )

                    if str(tags).strip():

                        st.caption(
                            f"🌿 {tags}"
                        )

                    # -------------------------------------
                    # SIMILARITY SCORE DISPLAY
                    # -------------------------------------

                    if score_column is not None:

                        score = destination[score_column]

                        if pd.notna(score):

                            score = float(score)

                            st.progress(
                                max(0.0, min(1.0, score))
                            )

                            st.caption(
                                f"Similarity score: {score:.3f} "
                                f"({score * 100:.1f}%)"
                            )

                    # -------------------------------------
                    # EXPLORE SIMILAR PLACES
                    # -------------------------------------

                    if st.button(
                        "Explore similar places →",
                        key=f"explore_{start}_{name}",
                        use_container_width=True
                    ):

                        run_search(name, similar=True)
                        st.rerun()


# =========================================================
# 10. FOOTER
# =========================================================

st.divider()

st.markdown(
    """
    <div class="footer">
        <h3 style="color:#28634B;">Explore India 🌿</h3>
        <p>Discover. Explore. Experience.</p>
        <p>Made with ❤️ using Python and Machine Learning</p>
    </div>
    """,
    unsafe_allow_html=True
)