from flask import Flask, render_template, request, redirect, url_for, session
import drowsiness_detector

app = Flask(__name__)
app.secret_key = 'your_secret_key_here'  # Needed to use sessions

# Start with empty user store
USERS = {}

@app.route('/')
def index():
    if 'username' in session:
        return redirect(url_for('home'))
    return redirect(url_for('login'))

@app.route('/login', methods=['GET', 'POST'])
def login():
    error = None
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        if username in USERS and USERS[username] == password:
            session['username'] = username
            return redirect(url_for('home'))
        else:
            error = "Invalid username or password"
    return render_template("login.html", error=error)

@app.route('/logout')
def logout():
    session.pop('username', None)
    return redirect(url_for('login'))

@app.route('/register', methods=['GET', 'POST'])
def register():
    error = None
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        if username in USERS:
            error = "Username already exists"
        else:
            USERS[username] = password
            session['username'] = username  # log in immediately
            return redirect(url_for('login'))
    return render_template("register.html", error=error)

@app.route('/home')
def home():
    if 'username' not in session:
        return redirect(url_for('login'))
    return render_template("home.html", user=session['username'])

@app.route('/run')
def run():
    if 'username' not in session:
        return redirect(url_for('login'))
    drowsiness_detector.start()
    return render_template("run.html")

@app.route('/test')
def test():
    if 'username' not in session:
        return redirect(url_for('login'))
    return render_template("test.html")

@app.route('/timeline')
def timeline():
    if 'username' not in session:
        return redirect(url_for('login'))
    return render_template("timeline.html")

if __name__ == "__main__":
    app.run(debug=True)
