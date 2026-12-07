import pytest

from src.agent import MusicRecommendationAgent
from src.recommender import load_songs


@pytest.fixture
def agent():
    songs = load_songs("data/songs.csv")
    return MusicRecommendationAgent(songs)


@pytest.fixture
def preferences():
    return {
        "genre": "pop",
        "mood": "happy",
        "energy": 0.8,
        "tempo_bpm": 120
    }


def test_agent_returns_requested_quantity(agent, preferences):
    result = agent.run(preferences, k=5)

    assert len(result["recommendations"]) == 5


def test_agent_adapts_retrieval_strategy(agent, preferences):
    result = agent.run(preferences, k=5)

    assert result["strategy"] == "broad"
    assert len(result["decision_log"]) == 3


def test_agent_accepts_strict_match(agent, preferences):
    result = agent.run(preferences, k=1)

    assert result["strategy"] == "strict"
    assert result["quality_passed"] is True


def test_invalid_energy_rejected(agent, preferences):
    preferences["energy"] = 1.5

    with pytest.raises(ValueError):
        agent.run(preferences)


def test_invalid_tempo_rejected(agent, preferences):
    preferences["tempo_bpm"] = -50

    with pytest.raises(ValueError):
        agent.run(preferences)


def test_empty_dataset_rejected():
    with pytest.raises(ValueError):
        MusicRecommendationAgent([])


def test_missing_preference_rejected(agent, preferences):
    del preferences["mood"]

    with pytest.raises(ValueError):
        agent.run(preferences)


def test_invalid_recommendation_count(agent, preferences):
    with pytest.raises(ValueError):
        agent.run(preferences, k=0)


def test_agent_consistency(agent, preferences):
    first = agent.run(preferences)
    second = agent.run(preferences)

    assert first == second


def test_agent_safe_fallback(agent, preferences):
    result = agent.run(
        preferences,
        k=5,
        minimum_score=10
    )

    assert result["quality_passed"] is False
    assert result["warning"] is not None
    assert len(result["decision_log"]) == 3


def test_unsupported_preferences(agent, preferences):
    preferences["genre"] = "unknown"
    preferences["mood"] = "unknown"

    result = agent.run(preferences)

    assert result["strategy"] == "broad"
    assert result["quality_passed"] is False
    assert result["warning"] is not None


def test_recommendation_scores_are_valid(agent, preferences):
    result = agent.run(preferences)

    for song, score, explanation in result["recommendations"]:
        assert 0 <= score <= 10
        assert explanation.strip()