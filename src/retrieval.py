from typing import Dict, List


def retrieve_songs(
    preferences: Dict,
    songs: List[Dict],
    strategy: str = "strict"
) -> List[Dict]:
    """Retrieve song candidates using a selected search strategy."""

    if strategy == "strict":
        return [
            song for song in songs
            if song["genre"] == preferences["genre"]
            and song["mood"] == preferences["mood"]
        ]

    elif strategy == "relaxed":
        return [
            song for song in songs
            if song["genre"] == preferences["genre"]
            or song["mood"] == preferences["mood"]
        ]

    elif strategy == "broad":
        return list(songs)

    else:
        raise ValueError(f"Unknown retrieval strategy: {strategy}")