# CineMatch AI 🎬

**CineMatch AI** is a premium Bollywood movie recommendation system that uses Content-Based Filtering to suggest movies based on your favorite genres and plot descriptions. Built with Flask and Scikit-Learn, it offers a sleek, modern user interface for a seamless discovery experience.

---

## 🚀 Features

- **Genre-Based Filtering**: Select multiple genres to find movies that match your specific taste.
- **Content-Based Recommendations**: Powered by TF-IDF and Cosine Similarity to analyze movie plots and metadata.
- **Modern UI/UX**: A responsive, glassmorphic design with smooth animations and interactive elements.
- **Fast & Scalable**: Efficient vectorization and similarity computation for near-instant results.

---

## 🛠️ Tech Stack

- **Backend**: Python, Flask
- **Machine Learning**: Scikit-Learn, Pandas, NumPy
- **Frontend**: HTML5, Vanilla CSS, JavaScript (ES6+)
- **Icons**: Font Awesome 6
- **Typography**: Google Fonts (Outfit, Playfair Display)

---

## 📁 Project Structure

```text
project anjusha/
├── app.py                # Flask application entry point
├── recommender_logic.py   # Core recommendation engine (TF-IDF + Cosine Similarity)
├── movie_recommender.py   # Command-line interface for testing
├── bollywood_movies.csv   # Dataset containing movie titles, genres, and plots
├── static/
│   ├── css/
│   │   └── style.css      # Premium styling and animations
│   └── js/
│       └── main.js        # Frontend interactivity and API handling
├── templates/
│   └── index.html         # Main web application interface
└── .gitignore            # Git exclusion rules
```

---

## ⚙️ Installation & Setup

1. **Clone the repository**:
   ```bash
   git clone https://github.com/anjushaalone20/CineMatch-Ai-Movie-recommendation-system
   cd CineMatch-Ai-Movie-recommendation-system
   ```

2. **Create a virtual environment** (optional but recommended):
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**:
   ```bash
   pip install flask pandas scikit-learn numpy
   ```

4. **Run the application**:
   ```bash
   python app.py
   ```

5. **Open your browser**:
   Navigate to `http://127.0.0.1:5000` to start exploring!

---

## 🧠 How It Works

1. **Data Preprocessing**: The system cleans movie titles and plot descriptions using regex and lowercase conversion.
2. **Feature Extraction**: It uses `TfidfVectorizer` to convert text data into numerical vectors.
3. **Genre Mapping**: A binary matrix is created for movie genres.
4. **Similarity Score**: When a user selects genres, the system calculates the `cosine_similarity` between the user's preference vector and the pre-computed movie feature matrix.
5. **Ranking**: The top N movies with the highest similarity scores are returned to the user.

---

## 👤 Author

**Anjusha**
- GitHub: [@anjushaalone20](https://github.com/anjushaalone20)

---

## 📜 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

Built with ❤️ for Bollywood Lovers.
