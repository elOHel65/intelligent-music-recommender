from pathlib import Path

import streamlit as st

from src.agent import MusicRecommendationAgent
from src.recommender import load_songs


st.set_page_config(
    page_title="Intelligent Music Recommender",
    page_icon="🎵",
    layout="wide"
)

st.title("🎵 Intelligent Music Recommender")
st.caption("An adaptive, explainable music recommendation system")

try:
    dataset_path = Path(__file__).parent / "data" / "songs.csv"
    songs = load_songs(str(dataset_path))
    agent = MusicRecommendationAgent(songs)

except (ValueError, OSError, KeyError) as error:
    st.error(f"Unable to load dataset: {error}")
    st.stop()


genres = sorted({song["genre"] for song in songs})
moods = sorted({song["mood"] for song in songs})

with st.sidebar:

    st.header("Your Music Preferences")

    genre = st.selectbox(
        "Preferred genre", genres
    )

    mood = st.selectbox(
        "Preferred mood", moods
    )

    energy = st.slider(
        "Target energy", 0.0, 1.0, 0.5, 0.05
    )

    tempo = st.slider(
        "Target tempo (BPM)", 20, 300, 120
    )

    k = st.slider(
        "Number of recommendations", 1, 10, 5
    )

    minimum_score = st.slider(
        "Minimum average match score",
        0.0, 10.0, 6.0, 0.5
    )

    generate = st.button(
        "Generate Recommendations",
        type="primary",
        use_container_width=True
    )


st.metric("Songs in dataset", len(songs))

if generate:

    preferences = {
        "genre": genre,
        "mood": mood,
        "energy": energy,
        "tempo_bpm": tempo
    }

    try:
        result = agent.run(
            preferences,
            k=k,
            minimum_score=minimum_score
        )

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Average Match Score",
            f"{result['average_score']:.2f}/10"
        )

        col2.metric(
            "Retrieval Strategy",
            result["strategy"].title()
        )

        col3.metric(
            "Agent Attempts",
            len(result["decision_log"])
        )

        if result["quality_passed"]:
            st.success("Recommendation quality requirements satisfied.")
        else:
            st.warning(result["warning"])

        st.subheader("Personalized Recommendations")

        for rank, (song, score, explanation) in enumerate(
            result["recommendations"], start=1
        ):

            with st.container(border=True):

                st.markdown(
                    f"### {rank}. {song['title']}"
                )

                st.write(f"Artist: {song['artist']}")
                st.write(f"Genre: {song['genre']}")
                st.write(f"Mood: {song['mood']}")

                st.write(f"Match score: {score:.2f}/10")
                st.progress(min(1.0, max(0.0, score / 10)))

                st.write(f"**Why recommended:** {explanation}")

                if score < minimum_score:
                    st.caption(
                        "This individual score is below "
                        "the selected average-score threshold."
                    )

        st.subheader("Agent Decision History")

        st.dataframe(
            result["decision_log"],
            use_container_width=True
        )

        st.info(
            "The agent automatically broadens its search "
            "when recommendation requirements are not met."
        )

    except (ValueError, KeyError, TypeError) as error:
        st.error(f"Unable to complete request: {error}")

else:
    st.info(
        "Select your music preferences and generate "
        "personalized recommendations."
    )

st.divider()

st.caption(
    "AI110 Final Project | Rule-Based Agentic Workflow | "
    "Content-Based Filtering | Explainable Recommendations"
)