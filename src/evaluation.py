from pathlib import Path

from src.agent import MusicRecommendationAgent
from src.recommender import load_songs


def main():
    dataset_path = (
        Path(__file__).resolve().parent.parent
        / "data" / "songs.csv"
    )

    songs = load_songs(str(dataset_path))
    agent = MusicRecommendationAgent(songs)

    experiments = [
        ("High-Energy Pop", "pop", "happy", 0.8, 120, 5),
        ("Chill Lofi", "lofi", "chill", 0.4, 80, 2),
        ("Intense Rock", "rock", "intense", 0.9, 150, 1),
        ("Conflicting Preferences", "rnb", "sad", 0.9, 140, 5),
        ("Unsupported Preferences", "unknown", "unknown", 0.5, 100, 5),
        ("Invalid Energy", "pop", "happy", 1.5, 120, 5)
    ]

    print("INTELLIGENT MUSIC RECOMMENDER")
    print("STRUCTURED RELIABILITY EVALUATION")
    print(f"Dataset size: {len(songs)} songs")
    print("Minimum average score: 6.0/10")

    for name, genre, mood, energy, tempo, k in experiments:

        preferences = {
            "genre": genre,
            "mood": mood,
            "energy": energy,
            "tempo_bpm": tempo
        }

        print("\n" + "=" * 60)
        print(f"Experiment: {name}")
        print(f"Input: {preferences}")
        print(f"Requested recommendations: {k}")

        try:
            result = agent.run(preferences, k=k)

            print(f"Final strategy: {result['strategy']}")
            print(f"Attempts: {len(result['decision_log'])}")
            print(f"Average score: {result['average_score']}")
            print(f"Quality passed: {result['quality_passed']}")

            print("\nDecision history:")

            for decision in result["decision_log"]:
                print(decision)

            print("\nRecommendations:")

            for rank, (song, score, explanation) in enumerate(
                result["recommendations"], start=1
            ):
                print(f"{rank}. {song['title']} - {score:.2f}/10")
                print(f"   Reason: {explanation}")

            if result["warning"]:
                print(f"Warning: {result['warning']}")

        except ValueError as error:
            print(f"Guardrail activated: {error}")


if __name__ == "__main__":
    main()