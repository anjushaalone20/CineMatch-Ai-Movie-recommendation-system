import pandas as pd
import numpy as np
import re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from scipy.sparse import hstack, csr_matrix

# ---- Config ----
CSV_PATH = "bollywood_movies.csv"
TOP_N = 12
GENRE_LIST = [
    "Action", "Comedy", "Drama", "Romance", "Thriller",
    "Biography", "Fantasy", "Horror", "Mystery", "Crime",
    "Adventure", "Family", "History", "Musical", "Sport"
]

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

def load_dataset(path=CSV_PATH):
    df = pd.read_csv(path)
    # Rename columns to match expected
    df = df.rename(columns={
        "movie_name": "title",
        "genre": "genres",
        "overview": "plot"
    })
    
    # Parse genres
    df["genres"] = df["genres"].apply(parse_genre_field)
    
    # Combine text fields
    df["text"] = df["title"].fillna("") + " " + df["plot"].fillna("")
    df["text_clean"] = df["text"].apply(clean_text)
    
    # Fill missing posters or years if needed (future proofing)
    if 'year' not in df.columns:
        df['year'] = "N/A"
    
    return df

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
        
        results = []
        for idx in top_idxs:
            row = self.df.iloc[idx]
            results.append({
                "title": row["title"],
                "year": row["year"],
                "genres": row["genres"],
                "plot": row["plot"],
                "score": float(sim_scores[idx])
            })
        return results
