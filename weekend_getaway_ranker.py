import pandas as pd
import math

def haversine(lat1, lon1, lat2, lon2):
    R = 6371
    phi1, phi2 = math.radians(lat1), math.radians(lat2)
    dphi = math.radians(lat2 - lat1)
    dlambda = math.radians(lon2 - lon1)

    a = math.sin(dphi / 2) ** 2 + \
        math.cos(phi1) * math.cos(phi2) * math.sin(dlambda / 2) ** 2

    return 2 * R * math.atan2(math.sqrt(a), math.sqrt(1 - a))

def rank_destinations(source_city, source_lat, source_lon, df):
    df = df.copy()

    df["distance_km"] = df.apply(
        lambda row: haversine(
            source_lat, source_lon,
            row["latitude"], row["longitude"]
        ),
        axis=1
    )

    df = df[df["distance_km"] <= 500]

    df["rating_norm"] = (df["rating"] - df["rating"].min()) / (df["rating"].max() - df["rating"].min())
    df["popularity_norm"] = (df["popularity"] - df["popularity"].min()) / (df["popularity"].max() - df["popularity"].min())
    df["distance_norm"] = 1 - (
        (df["distance_km"] - df["distance_km"].min()) /
        (df["distance_km"].max() - df["distance_km"].min())
    )

    df["score"] = (
        0.4 * df["rating_norm"] +
        0.3 * df["popularity_norm"] +
        0.3 * df["distance_norm"]
    )

    return df.sort_values(by="score", ascending=False)

if __name__ == "__main__":
    df = pd.read_csv("travel_data.csv")

    sources = {
        "Mumbai": (19.0760, 72.8777),
        "Delhi": (28.6139, 77.2090),
        "Bangalore": (12.9716, 77.5946)
    }

    for city, (lat, lon) in sources.items():
        print(f"\nTop Weekend Destinations from {city}")
        ranked = rank_destinations(city, lat, lon, df)
        print(
            ranked[
                ["place", "city", "distance_km", "rating", "popularity", "score"]
            ].head(5).to_string(index=False)
        )
