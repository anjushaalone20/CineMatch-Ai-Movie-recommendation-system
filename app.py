from flask import Flask, render_template, jsonify, request
import recommender_logic as rl

app = Flask(__name__)

# Initialize recommender
print("Loading recommendations engine...")
df = rl.load_dataset()
rec_engine = rl.GenreContentRecommender(df)
print("Engine ready.")


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/api/genres')
def get_genres():
    return jsonify(rl.GENRE_LIST)


@app.route('/api/recommend', methods=['POST'])
def recommend():
    data = request.json
    selected_genres = data.get('genres', [])

    if not selected_genres:
        return jsonify({"error": "No genres selected"}), 400

    results = rec_engine.recommend_by_genres(selected_genres)
    return jsonify(results)


if __name__ == '__main__':
    app.run(debug=True, port=5000)
