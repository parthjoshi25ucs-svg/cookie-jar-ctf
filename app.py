import os
from flask import Flask, render_template, session, jsonify, make_response

app = Flask(__name__)
app.secret_key = "snickerdoodle1987"
app.config['SESSION_COOKIE_NAME'] = 'bakery_session'
app.config['SESSION_COOKIE_HTTPONLY'] = True
app.config['SESSION_COOKIE_SAMESITE'] = 'Lax'

FLAG = os.environ.get('FLAG', 'COOKIES{wh0_b4k3d_th1s_c00k13}')


@app.before_request
def initialize_session():
    """Ensure every visitor has a session with role=customer"""
    if 'role' not in session:
        session['role'] = 'customer'


@app.route('/')
def home():
    """Home page with bakery introduction"""
    return render_template('home.html')


@app.route('/menu')
def menu():
    """Menu page listing cookie varieties"""
    cookies = [
        {
            'name': 'Snickerdoodle',
            'description': 'Our signature cookie since 1987! Cinnamon-sugar perfection.',
            'signature': True
        },
        {
            'name': 'Chocolate Chip',
            'description': 'Classic comfort with premium dark chocolate chunks.',
            'signature': False
        },
        {
            'name': 'Oatmeal Raisin',
            'description': 'Hearty oats with plump California raisins.',
            'signature': False
        },
        {
            'name': 'Peanut Butter',
            'description': 'Rich, nutty goodness with a fork-pressed top.',
            'signature': False
        },
        {
            'name': 'Sugar Cookie',
            'description': 'Buttery vanilla sweetness, perfect for decorating.',
            'signature': False
        },
        {
            'name': 'Double Chocolate',
            'description': 'Cocoa dough loaded with white chocolate chips.',
            'signature': False
        }
    ]
    return render_template('menu.html', cookies=cookies)


@app.route('/jar')
def jar():
    """The cookie jar - only accessible to head_baker"""
    user_role = session.get('role', 'customer')
    
    if user_role == 'head_baker':
        return render_template('jar.html', unlocked=True, flag=FLAG)
    else:
        response = make_response(render_template('jar.html', unlocked=False), 403)
        return response


@app.route('/robots.txt')
def robots():
    """Robots.txt with a hint pointing to the baker's note"""
    robots_txt = """User-agent: *
Disallow: /secret_recipes/
Disallow: /bakers_note.txt

# Please don't peek at our secret recipes!
"""
    response = make_response(robots_txt)
    response.headers['Content-Type'] = 'text/plain'
    return response


@app.route('/bakers_note.txt')
def bakers_note():
    """Hidden note with credential hint"""
    note = """INTERNAL MEMO - BAKER STAFF ONLY
=====================================
Date: March 15, 2024
From: Head Baker Margaret
To: All Baking Staff

IMPORTANT SECURITY NOTICE:

I've noticed some of you are still using our signature cookie 
name and founding year as your passwords. This is NOT secure!

Please update your credentials immediately. We can't keep using
"snickerdoodle1987" for everything. That's literally our most 
famous recipe and the year we opened!

I'll be changing all the systems next month.

- Margaret

P.S. The cookie jar combination needs updating too.
"""
    response = make_response(note)
    response.headers['Content-Type'] = 'text/plain'
    return response


@app.errorhandler(404)
def page_not_found(e):
    """Custom 404 page"""
    return render_template('404.html'), 404


@app.errorhandler(403)
def forbidden(e):
    """Custom 403 handler"""
    return render_template('jar.html', unlocked=False), 403


if __name__ == '__main__':
    # Production mode - debug must be False
    # Render sets PORT environment variable
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=False)
