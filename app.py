from flask import Flask, render_template, request, url_for, session, jsonify, redirect

app = Flask(__name__)
app.secret_key = 'your_secret_key_here'  # Replace with a secure random key in production

# Demo user store (in-memory)
USERS = {}

@app.route('/login', methods=['GET', 'POST'])
def login():
    message = request.args.get('message')
    error = None
    if request.method == 'POST':
        email = request.form.get('email')
        password = request.form.get('password')
        user = USERS.get(email)
        if user and user['password'] == password:
            session['user'] = {'username': user['username'], 'email': user['email']}
            return redirect(url_for('profile'))
        else:
            error = 'Invalid email or password.'
    return render_template('login.html', message=message, error=error)

@app.route('/signup', methods=['GET', 'POST'])
def signup():
    message = None
    error = None
    if request.method == 'POST':
        username = request.form.get('username')
        email = request.form.get('email')
        password = request.form.get('password')
        confirm_password = request.form.get('confirm_password')
        if email in USERS:
            error = 'Email already registered.'
        elif password != confirm_password:
            error = 'Passwords do not match.'
        else:
            USERS[email] = {'username': username, 'email': email, 'password': password}
            message = 'Sign up Successfull! You can now login.'
            return render_template('signup.html', message=message)
    return render_template('signup.html', error=error)

@app.route('/profile')
def profile():
    user = session.get('user')
    return render_template('profile.html', user=user)

@app.route('/logout', methods=['POST'])
def logout():
    session.pop('user', None)
    return redirect(url_for('login'))

@app.route('/remove_from_cart', methods=['POST'])
def remove_from_cart():
    index = int(request.form.get('index', -1))
    cart = session.get('cart', [])
    if 0 <= index < len(cart):
        cart.pop(index)
        session['cart'] = cart
    return redirect(url_for('cart'))

# Demo equipment data for each sport
SPORT_EQUIPMENT = {
    'football': [
        {'name': 'Football', 'img': '/static/football/ball.jpg'},
        {'name': 'Shin Guards', 'img': '/static/football/shin_guards.jpg'},
        {'name': 'Stockings', 'img': '/static/football/stockings.jpg'},
        {'name': 'Jersey', 'img': '/static/football/jersey.jpg'},
        {'name': 'Gloves', 'img': '/static/football/gloves.jpg'},
        {'name': 'Studds', 'img': '/static/football/studds.avif'}
    ],
    'tennis': [
        {'name': 'Tennis Racket', 'img': '/static/tennis_racket.jpg'},
        {'name': 'Tennis Ball', 'img': '/static/tennis_ball.jpg'},
        {'name': 'Tennis Shoes', 'img': '/static/tennis_shoes.jpg'}
    ],
    'basketball': [
        {'name': 'Basketball', 'img': '/static/Basketball.jpg'},
        {'name': 'Jersey', 'img': '/static/basketball_jersey.jpg'},
        {'name': 'Basketball Shoes', 'img': '/static/basketball_shoes.jpg'}
    ],
    'cricket': [
        {'name': 'Cricket Bat', 'img': '/static/Cricket.jpg'},
        {'name': 'Cricket Ball', 'img': '/static/cricket_ball.jpg'},
        {'name': 'Batting Gloves', 'img': '/static/cricket_gloves.jpg'}
    ],
    'hockey': [
        {'name': 'Hockey Stick', 'img': '/static/Hockey.jpg'},
        {'name': 'Hockey Ball', 'img': '/static/hockey_ball.jpg'},
        {'name': 'Hockey Shoes', 'img': '/static/hockey_shoes.jpg'}
    ],
    'badminton': [
        {'name': 'Badminton Racket', 'img': '/static/Badminton.jpg'},
        {'name': 'Shuttlecock', 'img': '/static/badminton_shuttlecock.jpg'},
        {'name': 'Badminton Shoes', 'img': '/static/badminton_shoes.jpg'}
    ],
    'volleyball': [
        {'name': 'Volleyball', 'img': '/static/Volleyball.jpg'},
        {'name': 'Knee Pads', 'img': '/static/volleyball_knee_pads.jpg'},
        {'name': 'Volleyball Shoes', 'img': '/static/volleyball_shoes.jpg'}
    ],
    'rugby': [
        {'name': 'Rugby Ball', 'img': '/static/rugby.avif'},
        {'name': 'Rugby Jersey', 'img': '/static/rugby_jersey.jpg'},
        {'name': 'Rugby Boots', 'img': '/static/rugby_boots.jpg'}
    ],
    'cycling': [
        {'name': 'Helmet', 'img': '/static/cycling.webp'},
        {'name': 'Cycling Gloves', 'img': '/static/cycling_gloves.jpg'},
        {'name': 'Cycling Shoes', 'img': '/static/cycling_shoes.jpg'}
    ],
    'golf': [
        {'name': 'Golf Club', 'img': '/static/golf_club.jpg'},
        {'name': 'Golf Ball', 'img': '/static/golf_ball.jpg'},
        {'name': 'Golf Shoes', 'img': '/static/golf_shoes.jpg'}
    ],
    'gunshooting': [
        {'name': 'Air Rifle', 'img': '/static/gunshooting.jpg'},
        {'name': 'Shooting Glasses', 'img': '/static/shooting_glasses.jpg'},
        {'name': 'Shooting Jacket', 'img': '/static/shooting_jacket.jpg'}
    ],
    'archery': [
        {'name': 'Recurve Bow', 'img': '/static/archery.avif'},
        {'name': 'Arrows', 'img': '/static/archery_arrows.jpg'},
        {'name': 'Arm Guard', 'img': '/static/archery_arm_guard.jpg'}
    ]
}

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/sport/<sport_name>')
def sport_section(sport_name):
    equipment = SPORT_EQUIPMENT.get(sport_name.lower(), [])
    return render_template('sport.html', sport=sport_name.capitalize(), equipment=equipment)

@app.route('/sport/<sport_name>/<equipment_name>')
def equipment_section(sport_name, equipment_name):
    return render_template('equipment.html', sport_name=sport_name, equipment_name=equipment_name.capitalize())

@app.route('/add_to_cart', methods=['POST'])
def add_to_cart():
    data = request.get_json()
    equipment = data.get('equipment')
    sport = data.get('sport')
    img = data.get('img')
    if 'cart' not in session:
        session['cart'] = []
    cart = session['cart']
    cart.append({'equipment': equipment, 'sport': sport, 'img': img})
    session['cart'] = cart
    return jsonify({'success': True, 'message': 'Added to cart'})

@app.route('/cart')
def cart():
    cart_items = session.get('cart', [])
    return render_template('cart.html', cart=cart_items)

if __name__ == '__main__':
    app.run(debug=True)
