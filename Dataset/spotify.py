import random
import pandas as pd
import numpy as np
from datetime import datetime, timedelta

# -----------------------------
# Configuration
# -----------------------------
# You can adjust the number of records to generate by changing this variable.


NUM_RECORDS = 10000

start_date = datetime(2018, 1, 1)

genres = ["Pop", "Hip-Hop", "Rock", "EDM", "Jazz", "Classical"]
seasons_map = {
    12: "Winter", 1: "Winter", 2: "Winter",
    3: "Spring", 4: "Spring", 5: "Spring",
    6: "Summer", 7: "Summer", 8: "Summer",
    9: "Autumn", 10: "Autumn", 11: "Autumn"
}

records = []

for i in range(NUM_RECORDS):

    track_id = f"TRK{i+1:05d}"
    track_name = f"Song_{i+1}"
    artist_name = f"Artist_{random.randint(1, 300)}"
    album_name = f"Album_{random.randint(1, 1000)}"

    release_date = start_date + timedelta(days=random.randint(0, 2500))
    genre = random.choice(genres)

    # -----------------------------
    # Audio Features
    # -----------------------------
    danceability = round(np.clip(np.random.normal(0.6, 0.15), 0, 1), 3)
    energy = round(np.clip(np.random.normal(0.65, 0.2), 0, 1), 3)
    valence = round(np.clip((danceability + energy) / 2 + np.random.normal(0, 0.1), 0, 1), 3)

    loudness = round(-60 + (energy * 60), 2)
    speechiness = round(np.clip(np.random.normal(0.1, 0.05), 0, 1), 3)
    acousticness = round(np.clip(1 - energy + np.random.normal(0, 0.1), 0, 1), 3)
    instrumentalness = round(np.clip(np.random.beta(2, 5), 0, 1), 3)
    liveness = round(np.clip(np.random.normal(0.2, 0.1), 0, 1), 3)
    tempo = random.randint(60, 180)
    duration_ms = random.randint(120000, 300000)
    key = random.randint(0, 11)
    mode = random.choice([0, 1])
    time_signature = random.choice([3, 4, 5])

    # -----------------------------
    # Popularity Logic
    # -----------------------------
    base_popularity = (
        danceability * 30 +
        energy * 25 +
        valence * 20 +
        (tempo / 200) * 10 +
        np.random.normal(0, 10)
    )

    popularity = int(np.clip(base_popularity, 1, 100))   # ✅ minimum 1

    # -----------------------------
    # Streaming & Engagement
    # -----------------------------
    streams = max(1, int(popularity * random.randint(5000, 15000)))  # ✅ never 0
    daily_streams = int(streams / random.randint(30, 365))

    playlist_count = random.randint(10, 500)
    playlist_reach = playlist_count * random.randint(1000, 10000)

    chart_position = random.randint(1, 200) if popularity > 60 else None
    weeks_on_chart = random.randint(1, 20) if chart_position else 0

    completion_rate = round(random.uniform(0.5, 0.95), 3)  # ✅ defined properly
    skip_rate = round(1 - completion_rate, 3)

    save_count = int(streams * random.uniform(0.05, 0.2))
    share_count = int(streams * random.uniform(0.01, 0.05))

    engagement_score = round((save_count + share_count) / streams, 3)
    virality_score = round(share_count / streams, 3)

    artist_avg_popularity = random.randint(30, 85)

    # -----------------------------
    # Engineered Features
    # -----------------------------
    tempo_bucket = "Slow" if tempo < 90 else "Medium" if tempo < 140 else "Fast"
    mood_score = round((valence + energy) / 2, 3)
    season = seasons_map[release_date.month]
    is_weekend_release = 1 if release_date.weekday() >= 5 else 0


    records.append([
        track_id, track_name, artist_name, album_name,
        release_date.strftime("%Y-%m-%d"), genre, popularity,
        danceability, energy, loudness, speechiness, acousticness,
        instrumentalness, liveness, valence, tempo, duration_ms,
        key, mode, time_signature,
        streams, daily_streams, playlist_count, playlist_reach,
        chart_position, weeks_on_chart, skip_rate, completion_rate,
        save_count, share_count,
        engagement_score, virality_score, artist_avg_popularity,
        tempo_bucket, mood_score, season, is_weekend_release
    ])
# -----------------------------
# Create DataFrame
# -----------------------------
columns = [
    "track_id","track_name","artist_name","album_name",
    "release_date","genre","popularity",
    "danceability","energy","loudness","speechiness","acousticness",
    "instrumentalness","liveness","valence","tempo","duration_ms",
    "key","mode","time_signature",
    "streams","daily_streams","playlist_count","playlist_reach",
    "chart_position","weeks_on_chart","skip_rate","completion_rate",
    "save_count","share_count",
    "engagement_score","virality_score","artist_avg_popularity",
    "tempo_bucket","mood_score","season","is_weekend_release"
]

df = pd.DataFrame(records, columns=columns)
df.to_csv("spotify_dataset.csv", index=False, encoding="utf-8")
print("Generated 10,000 Spotify records successfully!")