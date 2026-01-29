from flask import Flask, render_template, request, redirect, url_for, session, flash
import os

app = Flask(__name__)
app.secret_key = 'cinemawatch_secret_key_2028'

# Sample user data for demonstration
users = {
    'john@example.com': {
        'password': 'password123',
        'name': 'John Smith',
        'avatar': 'JS',
        'username': 'john',
        'email': 'john@example.com',
        'member_since': 'January 15, 2023',
        'account_tier': 'Premium',
        'watch_time': '142 hours'
    },
    'jane@example.com': {
        'password': 'password123',
        'name': 'Jane Doe',
        'avatar': 'JD',
        'username': 'jane',
        'email': 'jane@example.com',
        'member_since': 'February 20, 2023',
        'account_tier': 'Standard',
        'watch_time': '89 hours'
    }
}

# Sample movie history data
movie_history = {
    'john@example.com': [
        {
            'title': 'The Last Frontier',
            'genre': 'Action • Sci-Fi',
            'duration': '2h 28m',
            'rating': 8.7,
            'watched_at': 'Today at 8:45 PM',
            'platform': 'Web Browser',
            'description': 'In a dystopian future, a group of explorers venture beyond the known world to discover the truth about humanity\'s origins.',
            'poster': 'https://images.unsplash.com/photo-1536440136628-849c177e76a1?ixlib=rb-4.0.3&auto=format&fit=crop&w=400&q=80'
        },
        {
            'title': 'Echoes of Yesterday',
            'genre': 'Drama • Romance',
            'duration': '1h 52m',
            'rating': 7.9,
            'watched_at': 'Yesterday at 6:30 PM',
            'user_rating': 4,
            'reviewed': True,
            'description': 'A poignant story about love, loss, and the memories that shape our lives across decades.',
            'poster': 'https://images.unsplash.com/photo-1489599809516-9827b6d1cf13?ixlib=rb-4.0.3&auto=format&fit=crop&w=400&q=80'
        }
    ]
}

# Sample activity data
activities = {
    'john@example.com': [
        {'type': 'rating', 'movie': 'The Last Frontier', 'stars': 5, 'time': '2 hours ago'},
        {'type': 'favorite', 'movie': 'Echoes of Yesterday', 'time': '1 day ago'},
        {'type': 'list', 'list_name': 'Sci-Fi Classics', 'time': '3 days ago'}
    ]
}


@app.route('/')
def landingpage():
    """Render the landing page"""
    return render_template('landingpage.html')


@app.route('/dashboard')
def dashboard():
    """Render the dashboard page"""
    # Check if user is logged in
    if 'user' not in session:
        return redirect(url_for('landingpage'))

    return render_template('dashboard.html',
                           username=session['user']['name'],
                           user_avatar=session['user']['avatar'])


@app.route('/login', methods=['POST'])
def login():
    """Handle user login"""
    email = request.form.get('email')
    password = request.form.get('password')

    # Check if user exists and password matches
    if email in users and users[email]['password'] == password:
        session['user'] = {
            'email': email,
            'name': users[email]['name'],
            'avatar': users[email]['avatar'],
            'username': users[email]['username'],
            'account_tier': users[email]['account_tier'],
            'member_since': users[email]['member_since'],
            'watch_time': users[email]['watch_time']
        }
        return redirect(url_for('dashboard'))

    # If login fails, redirect back to landing page
    flash('Invalid email or password!')
    return redirect(url_for('landingpage'))


@app.route('/signup', methods=['POST'])
def signup():
    """Handle user signup (simplified version)"""
    email = request.form.get('email')
    name = request.form.get('name')
    password = request.form.get('password')

    # In a real app, you'd validate and save to database
    # For demo, we'll just create a temporary user
    if email not in users:
        users[email] = {
            'password': password,
            'name': name,
            'avatar': name[:2].upper(),
            'username': name.lower().replace(' ', ''),
            'email': email,
            'member_since': 'Today',
            'account_tier': 'Standard',
            'watch_time': '0 hours'
        }
        session['user'] = {
            'email': email,
            'name': name,
            'avatar': name[:2].upper(),
            'username': name.lower().replace(' ', ''),
            'account_tier': 'Standard',
            'member_since': 'Today',
            'watch_time': '0 hours'
        }
        return redirect(url_for('dashboard'))

    flash('Email already exists!')
    return redirect(url_for('landingpage'))


@app.route('/logout')
def logout():
    """Log out the user"""
    session.pop('user', None)
    return redirect(url_for('landingpage'))


@app.route('/profile')
def profile():
    """Render the profile page"""
    # Check if user is logged in
    if 'user' not in session:
        return redirect(url_for('landingpage'))

    user_email = session['user']['email']

    # Get user's movie history
    history = movie_history.get(user_email, [])

    # Get user's activities
    user_activities = activities.get(user_email, [])

    # Calculate stats
    stats = {
        'movies_watched': len(history),
        'reviews_posted': sum(1 for movie in history if movie.get('reviewed', False)),
        'favorites': 28,  # Sample data
        'watchlists': 5  # Sample data
    }

    return render_template('profile.html',
                           user=session['user'],
                           history=history,
                           activities=user_activities,
                           stats=stats)


if __name__ == '__main__':
    print("=" * 50)
    print("CINEMAWATCH Application Starting...")
    print("URL: http://localhost:5000")
    print("Press Ctrl+C to stop")
    print("=" * 50)
    app.run(debug=True, host='0.0.0.0', port=5000)