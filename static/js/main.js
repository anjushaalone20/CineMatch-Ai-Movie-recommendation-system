document.addEventListener('DOMContentLoaded', () => {
    const genreContainer = document.getElementById('genre-container');
    const recsBtn = document.getElementById('get-recs-btn');
    const clearBtn = document.getElementById('clear-btn');
    const resultsGrid = document.getElementById('results-grid');
    const resultsHeader = document.getElementById('results-header');
    const resultsLoader = document.getElementById('results-loader');

    let selectedGenres = new Set();

    // 1. Fetch available genres
    fetch('/api/genres')
        .then(res => res.json())
        .then(genres => {
            genreContainer.innerHTML = ''; // Clear loader
            genres.forEach(genre => {
                const chip = document.createElement('div');
                chip.className = 'genre-chip';
                chip.textContent = genre;
                chip.addEventListener('click', () => toggleGenre(genre, chip));
                genreContainer.appendChild(chip);
            });
        })
        .catch(err => {
            console.error('Error fetching genres:', err);
            genreContainer.innerHTML = '<p class="error">Failed to load genres. Please refresh.</p>';
        });

    // 2. Toggle Genre Selection
    function toggleGenre(genre, element) {
        if (selectedGenres.has(genre)) {
            selectedGenres.delete(genre);
            element.classList.remove('active');
        } else {
            selectedGenres.add(genre);
            element.classList.add('active');
        }
        recsBtn.disabled = selectedGenres.size === 0;
    }

    // 3. Clear Selections
    clearBtn.addEventListener('click', () => {
        selectedGenres.clear();
        document.querySelectorAll('.genre-chip').forEach(c => c.classList.remove('active'));
        recsBtn.disabled = true;
        resultsGrid.innerHTML = '';
        resultsHeader.classList.add('hidden');
    });

    // 4. Get Recommendations
    recsBtn.addEventListener('click', async () => {
        if (selectedGenres.size === 0) return;

        // UI Feedback
        resultsGrid.innerHTML = '';
        resultsHeader.classList.add('hidden');
        resultsLoader.classList.remove('hidden');
        recsBtn.disabled = true;

        try {
            const response = await fetch('/api/recommend', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ genres: Array.from(selectedGenres) })
            });

            const movies = await response.json();
            
            resultsLoader.classList.add('hidden');
            recsBtn.disabled = false;

            if (movies.error) {
                alert(movies.error);
                return;
            }

            if (movies.length === 0) {
                resultsGrid.innerHTML = '<p class="no-results">No movies found matching these criteria.</p>';
                return;
            }

            resultsHeader.classList.remove('hidden');
            movies.forEach(movie => {
                const card = document.createElement('div');
                card.className = 'movie-card glass';
                
                // Format genres for tags
                const genreTags = movie.genres.map(g => `<span class="genre-tag">${g}</span>`).join('');
                
                card.innerHTML = `
                    <div class="card-inner">
                        <div class="movie-score">${Math.round(movie.score * 100)}% Match</div>
                        <div class="movie-title">${movie.title}</div>
                        <div class="movie-year">${movie.year}</div>
                        <div class="movie-genres">${genreTags}</div>
                        <p class="movie-plot">${movie.plot || 'No plot overview available.'}</p>
                    </div>
                `;
                resultsGrid.appendChild(card);
            });

            // Scroll to results
            resultsHeader.scrollIntoView({ behavior: 'smooth' });

        } catch (err) {
            console.error('Error fetching recommendations:', err);
            resultsLoader.classList.add('hidden');
            recsBtn.disabled = false;
            alert('Something went wrong. Please try again.');
        }
    });
});
