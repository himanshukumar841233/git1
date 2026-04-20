import sqlite3
from flask import Flask,render_template,request,redirect,url_for,session,flash
# flash - > temporary message
app = Flask(__name__)
app.secret_key= "AIML12"
# entry point ->
#################################################
# Connection Function
def get_db_connection():
    conn = sqlite3.connect('database.db')
    conn.row_factory = sqlite3.Row
    return conn
###################################################
# We have to Create A Seesion
# Session - > temporary memory for logged in users
# Cookiiee - > temp memory for you browser - > login histroy
# Create a database - > Sqlite - > Library - > Sql queries and Store data permantnly


@app.route('/')
def home():  # put application's code here
    return render_template('home.html')


@app.route('/Register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form.get('username')
        email = request.form.get('email')
        password = request.form.get('password')
        conn = get_db_connection()
        cursor = conn.cursor()
        # Check if User is already exist or Not
        cursor.execute("SELECT * FROM users WHERE email = ?", (email,))
        user = cursor.fetchone()
        if user:
            conn.close()
            flash("User is Already Exist ", "error")
            return 'User already exists'

        # Insert data of new USer
        cursor.execute("INSERT INTO users (username, email, password) VALUES (?, ?, ?)", (username, email, password))
        conn.commit()
        conn.close()
        flash("Registration Successful")
        return redirect(url_for('login'))

    return render_template('register.html')

#######################################################################

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form.get('email')
        password = request.form.get('password')
        #Check user Exist or Not
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM users WHERE email = ? AND password=?" ,(email,password))
        user = cursor.fetchone()
        conn.close()
        if user:
            session['user'] = email
            return redirect(url_for('dashboard'))

        else:
            return '''
                        <h1>Invalid Email or Password<h1>
                        <br>
                        <a href="/Register">Kindly Create you'r Account First</a>'''

    # Get Request Som
    return render_template('login.html')
##################################################################################
@app.route('/dashboard')
def dashboard():
    user_email = session['user']
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM users where email = ?",(user_email,) )
    user = cursor.fetchone()
    conn.close()
    return render_template('dashboard.html', username=user['username'])
###############################################################################################
@app.route('/logout')
def logout():
    session.pop('user', None)
    return redirect(url_for('home'))

###############################################
if __name__ == '__main__' :
    app.run(debug=True, port=8000)
