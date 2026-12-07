import logging
from pathlib import Path

from src.recommender import load_songs
from src.agent import MusicRecommendationAgent


def main() -> None:
    """Run the intelligent music recommendation system."""

    logging.basicConfig(
        level=logging.INFO,
        format="%(levelname)s: %(message)s"
    )

    print("=" * 60)
    print("INTELLIGENT MUSIC RECOMMENDATION SYSTEM")
    print("=" * 60)

    try:
        dataset_path = (
            Path(__file__).resolve().parent.parent
            / "data" / "songs.csv"
        )

        songs = load_songs(str(dataset_path))
        agent = MusicRecommendationAgent(songs)

        print(f"\nLoaded {len(songs)} songs.")

        genres = sorted({song["genre"] for song in songs})
        moods = sorted({song["mood"] for song in songs})

        print("Available genres:", ", ".join(genres))
        print("Available moods:", ", ".join(moods))

        preferences = {
            "genre": input("\nPreferred genre: "),
            "mood": input("Preferred mood: "),
            "energy": input("Target energy (0-1): "),
            "tempo_bpm": input("Target tempo (BPM): ")
        }

        k = int(input("Number of recommendations: "))

        result = agent.run(preferences, k=k)

        print("\n" + "=" * 60)
        print("AGENT DECISION SUMMARY")
        print("=" * 60)

        for decision in result["decision_log"]:
            print(
                f"{decision['strategy'].upper()}: "
                f"{decision['candidates']} candidates, "
                f"average score {decision['average_score']}"
            )

        print("\nFinal strategy:", result["strategy"])
        print("Average score:", result["average_score"])
        print("Quality passed:", result["quality_passed"])

        print("\n" + "=" * 60)
        print("PERSONALIZED RECOMMENDATIONS")
        print("=" * 60)

        for rank, (song, score, explanation) in enumerate(
            result["recommendations"], start=1
        ):
            print(f"\n{rank}. {song['title']} - {song['artist']}")
            print(f"Genre: {song['genre']}")
            print(f"Mood: {song['mood']}")
            print(f"Score: {score:.2f}/10")
            print(f"Because: {explanation}")

        if result["warning"]:
            print("\nWarning:", result["warning"])

    except (ValueError, OSError, KeyError) as error:
        logging.error("Application error: %s", error)
        print(f"\nUnable to complete request: {error}")

    except (KeyboardInterrupt, EOFError):
        print("\nApplication closed safely.")


if __name__ == "__main__":
    main()