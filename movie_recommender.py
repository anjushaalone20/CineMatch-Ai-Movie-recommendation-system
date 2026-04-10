import pandas as pd
import numpy as np
import re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from scipy.sparse import hstack, csr_matrix

# ---- Config ----
CSV_PATH = "bollywood_movies.csv"
TOP_N = 10
GENRE_LIST = [
    "Action", "Comedy", "Drama", "Romance", "Thriller",
    "Biography", "Fantasy", "Horror", "Mystery", "Crime",
    "Adventure", "Family", "History", "Musical", "Sport"
]

# ---- Utilities ----
def clean_text(text: str) -> str:
    """Clean text for TF-IDF."""
    if not isinstance(text, str):
        return ""
    text = text.lower()
    text = re.sub(r"[^a-z0-9\s]", " ", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text

def parse_genre_field(g):
    """Convert genre field from string to list."""
    if isinstance(g, list):
        return g
    if isinstance(g, str):
        parts = re.split(r"[;,]", g)
        parts = [p.strip() for p in parts if p.strip()]
        return parts
    return []

# ---- Load dataset ----
def load_dataset(path=CSV_PATH):
    df = pd.read_csv(path)

    # Rename columns to match expected
    df = df.rename(columns={
        "movie_name": "title",
        "genre": "genres",
        "overview": "plot"
    })

    # Ensure required columns
    for col in ["title", "genres"]:
        if col not in df.columns:
            raise ValueError(f"CSV must include '{col}' column.")

    # Parse genres
    df["genres"] = df["genres"].apply(parse_genre_field)

    # Combine text fields
    df["text"] = df["title"].fillna("") + " " + df["plot"].fillna("")
    df["text_clean"] = df["text"].apply(clean_text)
    return df

# ---- Recommender ----
class GenreContentRecommender:
    def __init__(self, df: pd.DataFrame):
        self.df = df.reset_index(drop=True)
        self.genre_matrix = np.zeros((len(self.df), len(GENRE_LIST)), dtype=int)

        for i, g_list in enumerate(self.df["genres"]):
            for g in g_list:
                for idx, allowed in enumerate(GENRE_LIST):
                    if g.lower() == allowed.lower():
                        self.genre_matrix[i, idx] = 1

        self.genre_sparse = csr_matrix(self.genre_matrix)

        self.tfidf = TfidfVectorizer(max_features=1000, stop_words="english")
        self.tfidf_matrix = self.tfidf.fit_transform(self.df["text_clean"])

        self.feature_matrix = hstack([self.tfidf_matrix, self.genre_sparse])
        self.sim = cosine_similarity(self.feature_matrix)

    def recommend_by_genres(self, chosen_genres: list, top_n=TOP_N):
        """Recommend movies matching chosen genres."""
        qg = np.zeros((1, len(GENRE_LIST)), dtype=int)
        for g in chosen_genres:
            for idx, allowed in enumerate(GENRE_LIST):
                if g.lower() == allowed.lower():
                    qg[0, idx] = 1

        qtfidf = self.tfidf.transform([""])
        qfeat = hstack([qtfidf, csr_matrix(qg)])
        sim_scores = cosine_similarity(qfeat, self.feature_matrix).ravel()

        top_idxs = sim_scores.argsort()[::-1][:top_n]
        results = [(i, sim_scores[i]) for i in top_idxs]
        return results

# ---- CLI interaction ----
def run_cli():
    print("Loading dataset...")
    df = load_dataset(CSV_PATH)
    rec = GenreContentRecommender(df)
    print("Done. Number of movies loaded:", len(df))

    while True:
        print("\nWhat kind of movie would you like to watch?")
        print("You can choose one or more genres (comma-separated).")
        print("Available genres:", ", ".join(GENRE_LIST))
        inp = input("Enter genre(s), or 'exit' to quit: ").strip()

        if inp.lower() in ("exit", "quit"):
            print("Bye 👋")
            break

        chosen = [x.strip() for x in inp.split(",") if x.strip()]
        if not chosen:
            print("No genres input — try again.")
            continue

        recs = rec.recommend_by_genres(chosen, top_n=10)
        print(f"\nBecause you like {chosen}, here are some recommendations:\n")
        for idx, score in recs:
            row = df.iloc[idx]
            print(f"- {row['title']} ({row['year']}) — {', '.join(row['genres'])} — score {score:.3f}")

if __name__ == "__main__":
    run_cli()
