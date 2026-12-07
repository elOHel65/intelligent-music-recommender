import logging

from src.guardrails import validate_preferences, validate_dataset
from src.retrieval import retrieve_songs
from src.recommender import recommend_songs


logger = logging.getLogger(__name__)


class MusicRecommendationAgent:

    def __init__(self, songs):
        validate_dataset(songs)
        self.songs = songs

    def run(self, preferences, k=5, minimum_score=6.0):
        """Plan, retrieve, rank, evaluate and refine recommendations."""

        preferences = validate_preferences(preferences)

        if type(k) is not int or k <= 0:
            raise ValueError("k must be a positive integer.")

        if not 0 <= minimum_score <= 10:
            raise ValueError("Minimum score must be between 0 and 10.")

        strategies = ["strict", "relaxed", "broad"]
        decision_log = []

        for strategy in strategies:

            # ACT: Retrieve candidate songs
            candidates = retrieve_songs(
                preferences, self.songs, strategy
            )

            # Rank candidates
            recommendations = recommend_songs(
                preferences, candidates, k=k
            )

            # CHECK: Evaluate recommendation quality
            average_score = (
                sum(item[1] for item in recommendations)
                / len(recommendations)
                if recommendations else 0.0
            )

            sufficient_quantity = len(recommendations) >= k
            sufficient_quality = average_score >= minimum_score

            accepted = sufficient_quantity and sufficient_quality

            decision = {
                "strategy": strategy,
                "candidates": len(candidates),
                "recommendations": len(recommendations),
                "average_score": round(average_score, 2),
                "accepted": accepted
            }

            decision_log.append(decision)
            logger.info("Agent decision: %s", decision)

            if accepted:
                break

            # ADAPT: Continue with a broader strategy
            logger.info("Refining retrieval strategy.")

        if not accepted:
            logger.warning(
                "Unable to fully satisfy recommendation requirements."
            )

        return {
            "strategy": strategy,
            "recommendations": recommendations,
            "average_score": round(average_score, 2),
            "quality_passed": accepted,
            "decision_log": decision_log,
            "warning": None if accepted else (
                "Best available recommendations returned, "
                "but not all quality requirements were satisfied."
            )
        }