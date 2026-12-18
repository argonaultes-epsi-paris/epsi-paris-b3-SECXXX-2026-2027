import datetime
import hmac
import os
import re
import sqlite3
from hashlib import md5

from flask import Flask, redirect, render_template, request, url_for
from models import UserEmail, UserSubscribed

# create tables in sqlite
try:
    os.remove('newsletter.db')
except:
    pass
connection = sqlite3.connect('newsletter.db')
connection.execute('CREATE TABLE subscribers (email varchar(200) unique not null, subscribed_at datetime default current_timestamp, avatar text)')
connection.commit()
cursor = connection.cursor()
data = [
    ('gael@hotmail.com', datetime.datetime(2023, 1, 31, 10, 20),'<img src="https://testingbot.com/free-online-tools/random-avatar/50?u=1">'),
    ('super@msn.com', datetime.datetime(2023, 2, 28, 10, 20),'<img src="https://testingbot.com/free-online-tools/random-avatar/50?u=2">'),
    ('james@lycos.fr', datetime.datetime(1987, 1, 31, 10, 20),'<img src="https://testingbot.com/free-online-tools/random-avatar/50?u=3">'),
    ('tonton@caramail.fr', datetime.datetime(2010, 1, 31, 10, 20),'<img src="https://testingbot.com/free-online-tools/random-avatar/50?u=4">'),
    ('gamer@battle.net', datetime.datetime(2008, 1, 31, 10, 20),'<img src="https://testingbot.com/free-online-tools/random-avatar/50?u=5">')
]
cursor.executemany("INSERT INTO subscribers VALUES(?, ?, ?)", data)
connection.commit()
connection.execute('CREATE TABLE newsletters(email varchar(200) references subscribers(email), title varchar(200) not null, send_at datetime not null)')
connection.commit()
data_newsletters = [
    ('gael@hotmail.com', 'nature is wild', datetime.datetime(2023, 3, 29, 10, 20)),
    ('super@msn.com', 'nature is wild', datetime.datetime(2023, 3, 29, 10, 20)),
    ('james@lycos.fr', 'life is tough', datetime.datetime(2011, 6, 13, 10, 00)),
    ('tonton@caramail.fr', 'life is tough', datetime.datetime(2011, 6, 13, 10, 00)),
    ('gamer@battle.net', 'life is tough', datetime.datetime(2011, 6, 13, 10, 00))
]
cursor.executemany("INSERT INTO newsletters VALUES(?, ?, ?)", data_newsletters)
connection.commit()
connection.close()

SECRET_KEY=b'secret'

MAX_QUERIES=300

app_counter = {}

app = Flask(__name__)


# metrics

# root index
@app.route('/')
def index():
    return redirect(url_for('welcome'))

# display welcome page with form identifier
@app.route('/welcome')
def welcome():
    identifier = request.args.get('identifier', '')
    response = identifier
    if (len(identifier) == 2 and re.search('^[a-z]{2}$', identifier.lower())):
        if identifier in app_counter.keys():
            counter = app_counter[identifier]['counter'] + 1
            start_date = app_counter[identifier]['start_date']
        else:
            counter = 0
            start_date = datetime.datetime.now()
        app_counter[identifier] = {
            'counter': counter,
            'start_date': start_date,
            'last_date': datetime.datetime.now()
        }
        nb_seconds_elapsed = (app_counter[identifier]['last_date'] - app_counter[identifier]['start_date']).total_seconds()
        print(nb_seconds_elapsed)
        print(app_counter[identifier])
        if app_counter[identifier]['counter'] >= MAX_QUERIES and nb_seconds_elapsed > 300:
            response_hash = hmac.new(SECRET_KEY, identifier.encode('UTF-8'), md5)
            response = response_hash.hexdigest()
            app_counter[identifier]['counter'] = 0
            app_counter[identifier]['start_date'] = datetime.datetime.now()
    return render_template('welcome.html', identifier = response)

# display newsletter form to subscribe
@app.get('/subscribe')
def subscribe():
    email_input = request.args.get('email', '')
    user_email = UserEmail(email_input)
    user_subscribed = UserSubscribed(email_input)
    with sqlite3.connect('newsletter.db') as conn:
        res = conn.execute('SELECT email, subscribed_at FROM subscribers WHERE email = ?', (user_email.email,)) 
        result = res.fetchone()
        if result:
            user_subscribed.subscription_date = result[1]
    return render_template('subscribe.html', email = user_subscribed.email, sub = user_subscribed.subscription_date)

@app.post('/subscribe')
def subscribe_email():
    email_input = request.form['email']
    avatar_input = request.form['avatar']
    user_email = UserEmail(email_input, avatar_input)
    #html code to display avatar
    user_subscribed = UserSubscribed(email_input)
    with sqlite3.connect('newsletter.db') as conn:
        cursor = conn.cursor()
        try:
            cursor.execute('INSERT INTO subscribers(email, avatar) VALUES (?, ?)', (user_email.email,user_email.avatar))
        except Exception as e:
            print(e)
        cursor.execute('SELECT subscribed_at FROM subscribers WHERE email = ?', (user_email.email,))
        user_subscribed.subscription_date = cursor.fetchone()[0]
        conn.commit()
    return render_template('subscribe.html', email = user_subscribed.email, sub = user_subscribed.subscription_date)

#TODO: create a new route to display all subscribers
#TODO: create a new template
#Objectif: compter le nombre de fois qu'une page est affichée et envoyer l'info à un tiers

@app.get('/subscribers')
def all_subscribers():
    all_users = []
    with sqlite3.connect('newsletter.db') as conn:
        res = conn.execute('SELECT email, avatar FROM subscribers') 
        result = res.fetchall()
        for raw_user in result:
            all_users.append(UserEmail(raw_user[0], raw_user[1]))
    return render_template('listsubscribers.html', all_users = all_users)